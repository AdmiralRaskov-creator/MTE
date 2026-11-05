"""Kokoro-82M (ONNX) synthesis with misaki lexicon G2P (+ espeak fallback)."""
import json, os, re, sys
import numpy as np

S = os.environ.get("KOKORO_DIR") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODEL = os.path.join(S, "models", "kokoro-fp32.onnx")
VOICES = os.path.join(S, "models", "voices")
SR = 24000

import espeakng_loader
from phonemizer.backend.espeak.wrapper import EspeakWrapper
EspeakWrapper.set_library(espeakng_loader.get_library_path())
EspeakWrapper.set_data_path(espeakng_loader.get_data_path())

import spacy
import onnxruntime as ort
from misaki import en, espeak
import kokoro_onnx

_vocab = json.load(open(os.path.join(os.path.dirname(kokoro_onnx.__file__), "config.json")))["vocab"]


import nltk
nltk.data.path.insert(0, os.path.join(S, "models", "nltk_data"))
from nltk.tag.perceptron import PerceptronTagger
_tagger = PerceptronTagger(lang="eng")
_PUNCT_TAG = {".": ".", "?": ".", "!": ".", ",": ",", ";": ":", ":": ":", "\u2014": ":", "\u2013": ":", "-": "HYPH", "\u2026": ":"}


class TaggedNLP:
    """spaCy rule tokenizer + NLTK perceptron POS tags (Penn tags, like spaCy's tag_)."""
    def __init__(self):
        self.blank = spacy.blank("en")
    def __call__(self, text):
        doc = self.blank(text)
        words = [t.text for t in doc]
        tags = _tagger.tag(words) if words else []
        for t, (_, tag) in zip(doc, tags):
            if t.text in _PUNCT_TAG:
                tag = _PUNCT_TAG[t.text]
            elif t.text in ("\u201c", '"') :
                tag = "``"
            elif t.text == "\u201d":
                tag = "''"
            t.tag_ = tag
        return doc


class BlankG2P(en.G2P):
    """misaki G2P with a spaCy blank tokenizer and NLTK tags (no spaCy model download)."""
    def __init__(self, british=False):
        self.version = None
        self.british = british
        self.nlp = TaggedNLP()
        self.lexicon = en.Lexicon(british)
        self.fallback = espeak.EspeakFallback(british=british)
        self.unk = ""


_g2p = {}
def g2p(text, british):
    if british not in _g2p:
        _g2p[british] = BlankG2P(british)
    ps, toks = _g2p[british](text)
    return ps, toks

_sess = None
def session():
    global _sess
    if _sess is None:
        so = ort.SessionOptions()
        so.intra_op_num_threads = 4
        _sess = ort.InferenceSession(MODEL, so, providers=["CPUExecutionProvider"])
    return _sess

_voices = {}
def voice(name):
    if name not in _voices:
        _voices[name] = np.fromfile(os.path.join(VOICES, name + ".bin"), dtype=np.float32).reshape(-1, 1, 256)
    return _voices[name]

def tokens(ps):
    ids = [_vocab[c] for c in ps if c in _vocab]
    missing = sorted({c for c in ps if c not in _vocab})
    return ids, missing

def synth_ps(ps, voice_name, speed=1.0):
    ids, missing = tokens(ps)
    if len(ids) > 510:
        raise ValueError(f"too many phonemes ({len(ids)}): split the sentence")
    v = voice(voice_name)
    style = v[min(len(ids), len(v) - 1)]
    out = session().run(None, {
        "input_ids": np.array([[0, *ids, 0]], dtype=np.int64),
        "style": style.astype(np.float32),
        "speed": np.array([speed], dtype=np.float32),
    })[0]
    return out.reshape(-1), missing

def synth(text, voice_name, speed=1.0):
    british = voice_name.startswith("b")
    ps, _ = g2p(text, british)
    audio, missing = synth_ps(ps, voice_name, speed)
    return audio, ps, missing
