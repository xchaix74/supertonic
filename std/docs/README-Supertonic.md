...tambah penerangan produk di hujung...

## Product Description — Supertonic STD

### Executive Summary (BM)
Supertonic STD adalah server TTS offline, CPU sahaja, ikut kod owner 100%.
Sudah diuji dengan teks Melayu dari transcripts/ms/3.txt, guna lang id.
Hasil: audio Melayu Indonesia lelaki, jelas, boleh guna untuk teks Indonesia.
Bahasa Melayu Malaysia (ms) tidak disokong oleh owner. Voice cloning dari wav tidak disokong.
Training / tambah bahasa baharu tidak disokong oleh owner.

### Product Facts
- Model: supertonic-3
- Repo owner: Supertone/supertonic-3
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

### Evidence — Malay Test 3.txt
- Source: /opt/03-ai-heavy/audio/transcripts/ms/3.txt
- Size: 528 bytes
- Text: water tunnel, lembu, aerodinamik, aerofoil, bola golf
- Request: POST /v1/audio/speech, model supertonic-3, voice M1, lang id, speed 1.0, response_format wav
- Output: /tmp/supertonic-ms3.wav
- Size: 3184520 bytes
- Format: RIFF WAVE, Microsoft PCM, 16 bit, mono 44100 Hz
- Result heard by user: suara Melayu Indonesia lelaki, ok for Indonesian text
- Date: 07/12/2026 13:31 MYT

### Evidence — Language Check
- lang ms: 400, unsupported_lang, FAIL as expected, ms not in owner list
- lang id: 200, 356396 bytes for short text Selamat petang, ini ujian suara Bahasa Melayu, PASS
- lang na: 200, 356396 bytes for same short text, PASS as fallback guess
- Date: 07/12/2026 13:18 MYT

### Limits — Honest
- No ms support without retraining by owner
- No wav cloning
- No training code in owner repo
- Single synth at a time, synth_lock in routes.py, ONNX sessions not thread-safe

## Audio Formats — Owner Supported

### Executive Summary (BM)
Owner sokong 3 format sahaja: wav, flac, ogg. Opus, mp3, aac, pcm mentah tidak disokong.
Flac lebih kecil dari wav untuk teks sama, bunyi sama sebab lossless.
FAT nanti tambah ffmpeg sebagai converter luar owner untuk format lain.

### Evidence — Formats
- SUPPORTED_FORMATS in std/supertonic/server/audio.py: wav, flac, ogg
- wav: WAV, PCM_16, audio/wav, default kalau response_format None
- flac: FLAC, PCM_16, audio/flac
- ogg: OGG, VORBIS, audio/ogg, BELUM diuji lagi setakat nota ini
- opus: NOT supported, error 400 unsupported_response_format, real 0.006s, output 173 bytes JSON error sahaja, bukan audio
- mp3: NOT supported, owner sengaja tolak, bukan senyap keluar wav
- aac: NOT supported
- pcm raw: NOT supported, tiada dalam _FORMATS
- Opus reason owner: libsndfile OGG/OPUS encoder hanya terima 8/12/16/24/48 kHz, model 44100 Hz, owner lebih rela error jelas

### Evidence — FLAC vs WAV, Teks Sama EN
- Teks: Hello, this is a test of the English voice., voice M1, lang en, speed 1.0
- wav: /tmp/supertonic-en.wav, real 1.091s, 282668 bytes, RIFF WAVE 16 bit mono 44100 Hz
- flac: /tmp/supertonic-en.flac, real 1.436s, 101515 bytes, FLAC 16 bit mono 44.1 kHz 141312 samples
- Flac saiz: 101515 bytes = ~99 KB, bukan 7 KB, ~36 percent dari wav, lossless jadi bunyi sama
- opus: /tmp/supertonic-en.opus, real 0.006s, 173 bytes, isi JSON error, bukan audio
- Date: 07/12/2026 13:49 MYT dan 13:54 MYT

### Footprint — ONNX STD
- Assets: std/assets/ 383M, model ONNX + voice_styles
- Code: std/supertonic/ 156K, Python owner sahaja
- Image: supertonic-std:latest, ID 4785c8fc9824, DISK USAGE 1.26GB, CONTENT SIZE 488MB
- Container idle: CPU 0.03 percent, MEM 643.3MiB / 29.91GiB, 2.10 percent, PIDS 62, NET I/O 83.1kB / 6.57MB, BLOCK I/O 3.78MB / 123kB
- Container: a84d98f63f14, supertonic-std, Up 37 minutes, 0.0.0.0:8000->8000/tcp
- Memory model: RESIDENT, load sekali masa startup, kekal dalam RAM selagi container hidup, bukan on-demand
- Engine: Python 100 percent, ONNX Runtime CPUExecutionProvider, tiada versi C++ / C dalam owner repo
- Logs: docker logs supertonic-std tunjuk Started server, Application startup complete, Uvicorn on 0.0.0.0:8000, semua POST /v1/audio/speech 200 OK, 1x 400 Bad Request untuk ms, tiada crash

### FAT Plan — Bukan STD
- Tambah ffmpeg sebagai sidecar / converter luar owner untuk mp3, opus, aac
- Supertonic kekal keluar wav / flac / ogg, ffmpeg tukar lepas tu
- Overhaul untuk footprint kecil dalam FAT, STD kekal ikut owner 100 percent

## Correction — OGG PASS 07/12/2026 14:08 MYT

### Executive Summary (BM)
Pembetulan untuk bahagian atas: ogg sekarang sudah diuji dan PASS, bukan BELUM diuji lagi.

### Evidence — OGG PASS
- Request: POST /v1/audio/speech, model supertonic-3, voice M1, lang en, speed 1.0, response_format ogg
- Output: /tmp/supertonic-en.ogg, real 1.142s, 28903 bytes
- File: Ogg data, Vorbis audio, mono, 44100 Hz, ~86000 bps, created by Xiph.Org libVorbis I
- User dengar: lelaki, English, PASS
- Perbandingan teks sama: wav 282668 bytes, flac 101515 bytes, ogg 28903 bytes
- Kesimpulan: 3 format owner semua PASS — wav, flac, ogg
