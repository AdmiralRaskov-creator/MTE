"""Genera los audios del test con Kokoro-82M (ONNX) y calibra el ritmo por nivel.

Uso:
  python -I tools/generate_audio.py --tts <carpeta con tts.py> --out audio --manifest audio/manifest.json \
      [--report informe.txt] [--only a1-1,b2-3]

`tts.py` (backend, fuera del repo) debe exponer: SR, g2p(text, british) -> (fonemas, tokens),
synth_ps(fonemas, voz, velocidad) -> (audio float32, símbolos ausentes).

Calibración: se sintetiza cada frase a velocidad 1.0, se mide la duración de cada voz y se
elige una velocidad por voz para que el clip completo (pausas incluidas) se acerque a las
palabras por minuto objetivo del nivel (PACE en bank.py). Después se resintetiza, se
insertan las pausas, se normaliza la sonoridad (EBU R128) y se codifica en MP3.
"""
import argparse, importlib, json, os, re, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)
import numpy as np
import bank

SPEED_MIN, SPEED_MAX = 0.72, 1.45
LEAD_IN, TAIL = 0.35, 0.45
REFERENCE = ("The library opens at nine in the morning and closes at six in the evening. "
             "Students can borrow up to five books at a time, and they can keep them for three weeks. "
             "If you need help finding something, please ask at the information desk near the main entrance.")
_BASE = {}


def base_rate(tts, voice):
    """Palabras por segundo de la voz a velocidad 1.0 sobre un párrafo de referencia."""
    if voice not in _BASE:
        dur = 0.0
        for sent in sentences(REFERENCE):
            ps, _ = tts.g2p(sent, voice.startswith("b"))
            a, _ = tts.synth_ps(ps, voice, 1.0)
            dur += len(trim(a, tts.SR)) / tts.SR
        _BASE[voice] = words(REFERENCE) / dur
    return _BASE[voice]


def words(text):
    return len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'’-]*", text))


def sentences(text):
    parts = re.split(r"(?<=[.!?])\s+(?=[\[A-Z\"“])", text.strip())
    return [p for p in parts if p]


def trim(a, sr):
    """Recorta silencio inicial y final (umbral relativo al máximo de energía)."""
    f = int(sr * 0.01)
    n = len(a) // f
    if n == 0:
        return a
    rms = np.sqrt(np.mean(a[: n * f].reshape(n, f) ** 2, axis=1) + 1e-12)
    thr = rms.max() * 10 ** (-42 / 20)
    on = np.where(rms > thr)[0]
    if len(on) == 0:
        return a
    s = max(0, on[0] * f - int(0.04 * sr))
    e = min(len(a), (on[-1] + 1) * f + int(0.08 * sr))
    return a[s:e]


def fade(a, sr, ms=8):
    k = min(len(a) // 2, int(sr * ms / 1000))
    if k > 0:
        ramp = np.linspace(0, 1, k, dtype=np.float32)
        a = a.copy()
        a[:k] *= ramp
        a[-k:] *= ramp[::-1]
    return a


def plan_clip(clip):
    """Lista de turnos -> frases (texto para TTS, voz, pausa posterior)."""
    pace = bank.PACE[clip["level"]]
    units = []
    for ti, t in enumerate(clip["turns"]):
        sents = sentences(t.get("tts", t["text"]))
        for si, s in enumerate(sents):
            last_in_turn = si == len(sents) - 1
            last = last_in_turn and ti == len(clip["turns"]) - 1
            pause = 0.0 if last else (pace["turn_pause"] if last_in_turn else pace["sent_pause"])
            units.append({"text": s, "v": t["v"], "pause": pause})
    return units


def render(tts, units, speeds):
    out = [np.zeros(int(tts.SR * LEAD_IN), np.float32)]
    for u in units:
        a, missing = tts.synth_ps(u["ps"], u["v"], speeds[u["v"]])
        if missing:
            print("  ! símbolos sin vocabulario:", missing, file=sys.stderr)
        a = fade(trim(a.astype(np.float32), tts.SR), tts.SR)
        u["dur"] = len(a) / tts.SR
        out.append(a)
        if u["pause"]:
            out.append(np.zeros(int(tts.SR * u["pause"]), np.float32))
    out.append(np.zeros(int(tts.SR * TAIL), np.float32))
    return np.concatenate(out)


def encode(tts, audio, path):
    import soundfile as sf
    with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as tmp:
        sf.write(tmp.name, audio, tts.SR, subtype="FLOAT")
        wav = tmp.name
    try:
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", wav,
                        "-af", "highpass=f=60,loudnorm=I=-18:TP=-1.5:LRA=11",
                        "-ar", "24000", "-ac", "1", "-c:a", "libmp3lame", "-b:a", "48k", path], check=True)
    finally:
        os.unlink(wav)


def make_clip(tts, clip, outdir):
    pace = bank.PACE[clip["level"]]
    units = plan_clip(clip)
    british = lambda v: v.startswith("b")
    for u in units:
        u["ps"], _ = tts.g2p(u["text"], british(u["v"]))
    # 1) medición a velocidad 1.0
    render(tts, units, {u["v"]: 1.0 for u in units})
    voices = sorted({u["v"] for u in units})
    D = {v: sum(u["dur"] for u in units if u["v"] == v) for v in voices}
    total_words = sum(words(t["text"]) for t in clip["turns"])
    pauses = sum(u["pause"] for u in units)
    target_total = total_words * 60 / pace["wpm"]
    # Normalización entre voces: cada voz se acelera o frena según su ritmo base
    # (párrafo de referencia), y una velocidad común s fija el ritmo del clip.
    bases = {v: base_rate(tts, v) for v in voices}
    mean_base = float(np.mean(list(_BASE.values())))
    norm = {v: float(np.clip(mean_base / bases[v], 0.85, 1.2)) for v in voices}
    speech = max(target_total - pauses, 0.35 * target_total)
    s = sum(D[v] / norm[v] for v in voices) / speech
    hi = pace.get("max_speed", SPEED_MAX)
    speeds = {v: float(np.clip(s * norm[v], SPEED_MIN, hi)) for v in voices}
    # 2) render; si el ritmo real se desvía más de un 3 %, se corrige una vez
    audio = render(tts, units, speeds)
    content = len(audio) / tts.SR - LEAD_IN - TAIL
    ratio = content / target_total
    if abs(ratio - 1) > 0.03 and any(SPEED_MIN < x < hi for x in speeds.values()):
        speeds = {v: float(np.clip(x * ratio, SPEED_MIN, hi)) for v, x in speeds.items()}
        audio = render(tts, units, speeds)
        content = len(audio) / tts.SR - LEAD_IN - TAIL
    path = os.path.join(outdir, clip["id"] + ".mp3")
    encode(tts, audio, path)
    return {
        "id": clip["id"], "level": clip["level"], "seconds": round(len(audio) / tts.SR, 2),
        "words": total_words, "wpm": round(total_words * 60 / content), "target_wpm": pace["wpm"],
        "speeds": {k: round(v, 3) for k, v in speeds.items()},
        "units": [{"v": u["v"], "text": u["text"], "ps": u["ps"]} for u in units],
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tts", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--manifest", required=True)
    ap.add_argument("--report")
    ap.add_argument("--only", default="")
    args = ap.parse_args()
    sys.path.insert(0, os.path.abspath(args.tts))
    tts = importlib.import_module("tts")
    bank.check()
    os.makedirs(args.out, exist_ok=True)
    manifest = {}
    if os.path.exists(args.manifest):
        manifest = json.load(open(args.manifest))
    only = {x for x in args.only.split(",") if x}
    clips = list(bank.CLIPS)
    sc = bank.SOUND_CHECK
    clips.append({"id": sc["id"], "level": "B1", "turns": [{"spk": "", "v": sc["v"], "text": sc["text"]}], "questions": []})
    for clip in clips:
        if only and clip["id"] not in only:
            continue
        info = make_clip(tts, clip, args.out)
        manifest[clip["id"]] = info
        print(f"{info['id']:12s} {info['seconds']:6.1f}s  {info['words']:3d} palabras  {info['wpm']:3d} ppm (obj. {info['target_wpm']})  vel={info['speeds']}", flush=True)
        json.dump(manifest, open(args.manifest, "w"), ensure_ascii=False, indent=1)
    if args.report:
        with open(args.report, "w") as f:
            for cid, info in manifest.items():
                f.write(f"## {cid}  {info['wpm']} ppm  {info['speeds']}\n")
                for u in info["units"]:
                    f.write(f"  [{u['v']}] {u['text']}\n      {u['ps']}\n")


if __name__ == "__main__":
    main()
