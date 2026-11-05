# Test de listening A1–C2

Prueba de nivel de **comprensión auditiva en inglés** alineada con el MCER (Marco Común Europeo).
36 preguntas como máximo (6 por nivel), 25 audios con voces neuronales británicas y americanas,
flujo adaptativo por bloques y estimación estadística del nivel con su margen de error.

## Cómo usarlo

- Versión publicada (privada hasta que se comparta): https://claude.ai/artifact/Kvs5mz1ev838kEVEPP3vrZ
- Abre `index.html` desde un servidor local (los audios se cargan por ruta relativa):

  ```bash
  cd test-listening && python3 -m http.server 8000
  ```

  y visita `http://localhost:8000/`.
- El progreso se guarda en el navegador; si la página se abre como artefacto de claude.ai,
  el resultado también se guarda en la cuenta de quien hace el test.

## Diseño de la prueba

| Nivel | Audios | Ritmo aprox. | Qué se evalúa |
|---|---|---|---|
| A1 | 6 frases cortas | ~109 palabras/min, pausas largas | horas, precios, fechas, deletreo |
| A2 | 6 diálogos breves | ~125 | compras, planes, direcciones, mensajes |
| B1 | 4 (avisos, mensajes, relato) | ~151 | idea principal y detalles |
| B2 | 3 (entrevista, discusión, charla) | ~168 | opiniones, propósito de un ejemplo |
| C1 | 3 (clase, pódcast, reunión) | ~183 | matices, registro, lo que se insinúa |
| C2 | 3 (conversación, ensayo, entrevista) | ~198 | ironía, atenuación, argumentación densa |

Las cifras exactas de cada audio (duración, palabras por minuto, velocidad de síntesis y
fonemas) están en `audio/manifest.json`.

- Las preguntas y opciones están en español para medir el oído y no la lectura en inglés.
- Cada audio se puede escuchar dos veces; hay opción «No lo sé» para no tener que adivinar.
- Regla de parada: un bloque con 2/6 aciertos o menos, o dos bloques seguidos con 3/6 o menos.

### Puntuación

Modelo de respuesta al ítem de tres parámetros con azar fijo: P(acierto) = 0,25 + 0,75·σ(2,4·(θ − b)),
donde *b* es el nivel de la pregunta (A1 = 1 … C2 = 6). Se calcula la distribución posterior de θ
en una rejilla (prior uniforme) y de ahí la probabilidad de cada nivel; los cortes están en
θ = k − 0,05. Si el nivel más probable no llega al 65 % y el contiguo supera el 25 %, el
resultado se presenta como frontera (por ejemplo, «B1+ · frontera entre B1 y B2»).
El perfil por destrezas compara los aciertos en cada tipo de pregunta con los esperados
para la θ estimada.

Es una estimación orientativa, no un certificado oficial.

## Estructura

- `bank.py`: banco de ítems (fuente única): transcripciones, preguntas, claves, explicaciones y ritmo por nivel.
- `page.html`: plantilla de la página (HTML, CSS y JS sin dependencias).
- `index.html`: página generada, lista para abrir.
- `audio/`: MP3 mono, 24 kHz, 48 kb/s, normalizados a −18 LUFS, más `manifest.json`.
- `tools/generate_audio.py`: síntesis, calibración del ritmo y codificación.
- `tools/tts.py`: backend Kokoro-82M (ONNX) con G2P de misaki y etiquetado POS de NLTK.
- `tools/build_page.py`: incrusta el banco y las duraciones reales en la página.

## Regenerar los audios

Requiere Python 3.12, `ffmpeg` con `libmp3lame` y los paquetes `onnxruntime numpy misaki spacy
phonemizer-fork espeakng-loader num2words nltk soundfile kokoro-onnx`. Los modelos no están en
el repositorio; colócalos en `test-listening/models/` (o en la carpeta indicada por `KOKORO_DIR`):

- `models/kokoro-fp32.onnx`: Kokoro-82M v1.0 en ONNX (fp32).
- `models/voices/*.bin`: voces de Kokoro (las del paquete npm `kokoro-js@1.2.1`).
- `models/nltk_data/taggers/averaged_perceptron_tagger_eng/`: etiquetador de NLTK.

```bash
python -I tools/generate_audio.py --tts tools --out audio --manifest audio/manifest.json
python -I tools/build_page.py --manifest audio/manifest.json --out /tmp/artifact.html --standalone index.html
```

## Créditos

Voces sintetizadas con [Kokoro-82M](https://huggingface.co/hexgrad/Kokoro-82M) (Apache-2.0),
fonemas con misaki (Apache-2.0) y espeak-ng, etiquetado gramatical con NLTK.
