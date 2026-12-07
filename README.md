# Supertonic STD — TTS Offline, CPU Only

## Executive Summary (BM)
Supertonic STD adalah server TTS offline, CPU sahaja, ikut kod owner 100%.
Sudah diuji dengan teks Melayu dari transcripts/ms/3.txt, guna lang id.
Hasil: audio Melayu Indonesia lelaki, jelas, boleh guna untuk teks Indonesia.
Bahasa Melayu Malaysia (ms) tidak disokong oleh owner. Voice cloning dari wav tidak disokong.
Training / tambah bahasa baharu tidak disokong oleh owner.

## Product Facts
- Model: supertonic-3
- Repo owner: Supertone / supertonic-3
- Revision pinned: 724fb5abbf5502583fb520898d45929e62f02c0b
- Engine: ONNX Runtime, CPUExecutionProvider only
- Sample rate: 44100 Hz
- Voices builtin: F1-F5, M1-M5, total 10
- Languages owner: 31 languages + na fallback, total 32 in AVAILABLE_LANGUAGES
- Bahasa Melayu Malaysia (ms): NOT in SUPPORTED_LANGUAGES
- Bahasa Indonesia (id): YES, in SUPPORTED_LANGUAGES
- na: NOT a language, UNKNOWN_LANGUAGE fallback, wraps text with <na>...</na>
- Endpoints owner: GET /v1/health, GET /v1/styles, POST /v1/styles/import, POST /v1/tts, POST /v1/audio/speech, POST /v1/tts/batch
- Custom voice: JSON only, must have style_ttl + style_dp, each with dims + data
- Voice cloning from wav: NOT supported by owner
- Training / fine-tune: NOT provided by owner, inference only
- Port STD: 8000
- Container STD: supertonic-std
- Image DH: xchaix74/supertonic-std

## What Is NOT In This Repo
- assets/ is NOT in GH (see .gitignore). 383M weights owner.
- original-owner/ is NOT in GH. Local reference only.
- HANDOVER / NOTA files are NOT in GH. Local only.
- Test wav / opus files are NOT in GH. Local only.
- Backup zip is NOT in GH. Local only.

## How To Get Assets
- Assets come from owner source, not from this repo.
- You need: std/assets/onnx/*.onnx + tts.json + unicode_indexer.json + std/assets/voice_styles/*.json
- Files: duration_predictor.onnx, text_encoder.onnx, vector_estimator.onnx, vocoder.onnx, tts.json, unicode_indexer.json, F1-F5.json, M1-M5.json
- Do NOT re-upload weights as your own. Follow OpenRAIL-M terms in LICENSE.
- Place them at: std/assets/onnx/ and std/assets/voice_styles/ before build.
- Build will fail if assets missing — app_main.py uses local assets only, no download.

## Quick Start — Container Image (DH)
- Pull: xchaix74/supertonic-std
- Run: container run, port 8000, with std/assets/ mounted at /app/assets if you build from source, or use image that already has assets per your own build.
- Check: GET http://127.0.0.1:8000/health — expect status ok, ready true, model supertonic-3
- Speak: POST http://127.0.0.1:8000/v1/audio/speech with model supertonic-3, voice M1, lang en, response_format wav

## Quick Start — Build From Source
- Put assets in std/assets/ first (see above).
- Build: cd std && container build -t supertonic-std .
- Run: container run -d --name supertonic-std -p 8000:8000 supertonic-std
- On node1, dev.sh in std/scripts/ does build + start + selftest. dev.sh is for node1 local use only, not for outside users.
- Test: curl POST /v1/audio/speech, input Hello, this is a test of the English voice., voice M1, lang en, response_format wav

## Audio Formats — Owner Supported
- Owner supports 3 formats only: wav, flac, ogg. Opus, mp3, aac, raw pcm NOT supported.
- wav: WAV, PCM_16, audio/wav, default if response_format None
- flac: FLAC, PCM_16, audio/flac
- ogg: OGG, VORBIS, audio/ogg
- opus: NOT supported, error 400 unsupported_response_format, message set response_format to one of: wav, flac, ogg
- mp3: NOT supported, owner refuses clearly, not silent wav
- aac: NOT supported
- Evidence: SUPPORTED_FORMATS in std/supertonic/server/audio.py = wav, flac, ogg

## Evidence — Formats, Same Text EN
- Text: Hello, this is a test of the English voice., voice M1, lang en, speed 1.0
- wav: real 1.091s, 282668 bytes, RIFF WAVE 16 bit mono 44100 Hz
- flac: real 1.436s, 101515 bytes, FLAC 16 bit mono 44.1 kHz 141312 samples, ~36 percent of wav, lossless, same sound
- ogg: real 1.142s, 28903 bytes, Ogg Vorbis mono 44100 Hz, ~86000 bps, smallest, lossy
- opus: real 0.006s, 173 bytes, JSON error only, not audio
- Conclusion: 3 owner formats all PASS — wav, flac, ogg

## Evidence — Language Matrix, Short Text
- Engine: supertonic-3, ONNX CPU, container supertonic-std, Port 8000, Voice M1, speed 1.0, response_format wav
- en: Hello, this is a test of the English voice., real 1.091s, 282668 bytes, user heard: male English clear
- de: Guten Tag, das ist ein Test der deutschen Stimme., real 1.758s, 319532 bytes
- es: Buenas tardes, esta es una prueba de voz en espanol., real 1.735s, 374828 bytes, user heard: audio good
- fr: Bonjour, ceci est un test de voix francaise., real 1.695s, 325676 bytes, user heard: good
- ja: Konnichiwa, kore wa nihongo no onsei tesuto desu. (romaji), real 1.702s, 374828 bytes, user heard: sounds like Japanese person
- id: Selamat petang, ini ujian suara Bahasa Indonesia., real 1.698s, 387116 bytes, user heard: Indonesian Malay very fluent and clear
- Note: long text will take longer than this short-text matrix.

## Evidence — Malay Test 3.txt
- Source: transcripts/ms/3.txt, 528 bytes
- Text: water tunnel, lembu, aerodinamik, aerofoil, bola golf
- Request: POST /v1/audio/speech, model supertonic-3, voice M1, lang id, speed 1.0, response_format wav
- Output: 3184520 bytes, RIFF WAVE, PCM, 16 bit, mono 44100 Hz
- Result heard by user: suara Melayu Indonesia lelaki, ok for Indonesian text
- Date: 07/12/2026 13:31 MYT

## Evidence — Language Check
- lang ms: 400, unsupported_lang, FAIL as expected, ms not in owner list
- lang id: 200, PASS
- lang na: 200, PASS as fallback guess

## Footprint — ONNX STD
- Assets: std/assets/ 383M, model ONNX + voice_styles
- Code: std/supertonic/ 156K, Python owner only
- Image: supertonic-std, DISK USAGE 1.26GB, CONTENT SIZE 488MB
- Container idle: CPU 0.03 percent, MEM 643.3MiB / 29.91GiB, 2.10 percent, PIDS 62
- Memory model: RESIDENT, load once at startup, stays in RAM while container lives, not on-demand
- Engine: Python 100 percent, ONNX Runtime CPUExecutionProvider, no C++ / C version in owner repo for STD
- Logs: Started server, Application startup complete, Uvicorn on 0.0.0.0:8000, POST /v1/audio/speech 200 OK many, 1x 400 for ms, no crash

## Limits — Honest
- No ms support without retraining by owner
- No wav cloning
- No training code in owner repo
- Single synth at a time, synth_lock in routes.py, ONNX sessions not thread-safe

## FAT Plan — Not STD
- Add ffmpeg as sidecar / converter outside owner for mp3, opus, aac
- Supertonic stays wav / flac / ogg, ffmpeg converts after
- Overhaul for small footprint in FAT, STD stays owner 100 percent

## License
- See LICENSE in this repo: wrapper GFGF @ 2GF, owner code owner license, model OpenRAIL-M.
- Contact: via GH only. No email published.
