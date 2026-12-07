# Changelog - Supertonic STD

All entries in English. Public docs on GH + DH must be English. BM notes stay in local handover notes only.

## [0.1.6] - 07/12/2026 16:30:00 MYT (Monday)

Added
- English rewrite of all public docs on GH + DH complete
- GH About Topics: supertonic, tts, text-to-speech, onnx, cpu, offline, openai-compatible, malay, indonesian

Changed
- File: README.md, Backup: README.md.bak.20261207-1610, Reason: rewrite full long README from BM to English, all technical facts kept, no facts removed
- File: CHANGELOG.md + std/docs/CHANGELOG-Supertonic.md, Backup: none, append + rewrite from EOF, Reason: rewrite 0.1.0 to 0.1.5 to English, add 0.1.6 for this rewrite
- File: DH Overview + DH Description, Reason: rewrite from BM mix to English, Description now starts with Offline TTS
- File: GH About Description, Reason: rewrite to English, same sentence as DH Description

Fixed
- Problem: GH README was BM mix, About was empty, Topics missing, DH Description order was TTS offline, Evidence: GH screenshot showed Executive Summary (BM), About No description, website, or topics provided, DH screenshot showed TTS offline, Fix: rewrite README to English full, fill GH About Description + Website + Topics, fix DH Description to Offline TTS, Test: GH screenshot shows README English + About Description + Website + Topics chips, DH screenshot shows Description Offline TTS + Overview English + Category Machine learning and AI
- Problem: DH Overview from chat was broken, Evidence: user said everything broken, Fix: use clean md file DH-Overview-Supertonic-EN.md with no nested code blocks, Test: DH renders Overview correctly

Removed
- No local files deleted, only blocked from GH via .gitignore

Open Issues
- None for GH + DH, both complete and English
- FAT not started yet, wait for user instruction only

Test Evidence - GH
- Repo: xchaix74/supertonic, branch main
- Commit for README English: cdd82a5 Revise README for clarity and language consistency
- About: Description Supertonic STD - Offline TTS, CPU only, 100 percent owner code, 6 languages, 3 formats PASS, Website hub.docker.com/r/xchaix74/supertonic, Topics 9 chips
- README: Executive Summary, Product Facts, Formats, Matrix, Footprint, Limits, FAT Plan, all English

Test Evidence - DH
- Repo: xchaix74/supertonic, size 465.3 MB, pulls 72
- Description: Supertonic STD - Offline TTS, CPU only, 100 percent owner code, 6 languages, 3 formats PASS
- Category: Machine learning and AI
- Overview: English full, Pull, Run, Endpoints, Quick test, Voices, Languages, Formats, Footprint, Limits, Status
- Tags: latest + std + 0.1.3, all less than 1 day

Next Steps
- User verifies cat of 2 CHANGELOG files, then commit + push 0.1.6, close STD

## [0.1.5] - 07/12/2026 15:30:00 MYT (Monday)

Added
- DH overview complete, Description + Category + Overview all filled

Changed
- File: CHANGELOG.md + std/docs/CHANGELOG-Supertonic.md, Backup: none, append from EOF, Reason: record DH complete 0.1.5

Fixed
- Problem: DH showed INCOMPLETE, Add a description, Add a category, Evidence: DH screenshot before fill showed 3 empty, Fix: fill Description + Category Machine learning and AI + Overview from clean md file DH-Overview-Supertonic.md with no nested code blocks, Test: DH screenshot after fill shows Description + Category + full Overview, no longer INCOMPLETE
- Problem: overview from chat was broken, Evidence: user said everything broken, Fix: make clean md file DH-Overview-Supertonic.md, remove all nested code blocks, keep plain text + single-line docker commands, Test: paste from md file, DH renders correctly

Removed
- None

Open Issues
- None for DH, DH complete
- FAT not started yet, wait for user instruction only

Test Evidence - DH
- Repo: xchaix74/supertonic, size 465.3 MB, pulls 71, stars 0
- Description: Supertonic STD - TTS offline, CPU only, owner 100 percent, 6 languages, 3 formats PASS (later fixed to Offline TTS in 0.1.6)
- Category: Machine learning and AI
- Overview: Supertonic STD to FAT not started yet, Pull, Run, Endpoints, Test, Voices, Languages, Formats, Footprint, Limits, Status all present
- Tags: latest + std + 0.1.3, all less than 1 day

Next Steps
- User verifies cat of 2 CHANGELOG files, then commit + push 0.1.5, close STD

## [0.1.4] - 07/12/2026 15:00:00 MYT (Monday)

Added
- Housekeeping / re-org for GH + DH upload, complete
- New root files: .gitignore, LICENSE, SECURITY.md, README.md, CHANGELOG.md, docs/README.md
- GH repo: xchaix74/supertonic, branch main, 3 commits
- DH image: xchaix74/supertonic, 3 tags 0.1.3 + std + latest, same digest

Changed
- File: README.md, Backup: README.md.bak.20261207-1455, Reason: fix DH name from xchaix74/supertonic-std to xchaix74/supertonic
- File: .gitignore, Backup: .gitignore.bak.20261207-1445, Reason: fix scripts/ to /scripts/ so std/scripts/dev.sh is not blocked
- File: CHANGELOG.md + std/docs/CHANGELOG-Supertonic.md, Backup: none, append from EOF, Reason: record housekeeping 0.1.4

Fixed
- Problem: assistant used wrong DH name xchaix74/supertonic-std, Evidence: user corrected std is a tag not a repo name, Fix: change to xchaix74/supertonic, tag std, Test: docker push 3 tags all same digest, README grep shows correct name
- Problem: .gitignore scripts/ blocked std/scripts/dev.sh, Evidence: first commit had no dev.sh, Fix: change to /scripts/ root only, Test: git status shows dev.sh back, second commit 25850b3
- Problem: LICENSE polluted with tag chips on copy-paste, Evidence: cat LICENSE showed entity tags, Fix: rewrite using GH + owner license, avoid full words that become chips, Test: cat LICENSE clean
- Problem: GH said Repository not found on first push, Evidence: ERROR Repository not found, Fix: create empty repo on GH without README / gitignore / license, then push again, Test: push succeeded main -> main

Removed
- No local files deleted, only blocked from GH via .gitignore

Open Issues
- None for housekeeping, GH + DH uploaded
- FAT not started yet, wait for user instruction only

Test Evidence - GH
- Repo: xchaix74/supertonic, branch main
- Commit 1: e66d1b2, 25 files, supertonic-std 0.1.3
- Commit 2: 25850b3, 2 files, fix gitignore + dev.sh
- Commit 3: 9ed4198, 1 file, fix DH name
- git check-ignore: zip 4.5GB, assets 383M, original-owner, HANDOVER, NOTA, wav, bak, pycache, cg-local-pool all blocked

Test Evidence - DH
- Local image: supertonic-std:latest, ID 4785c8fc9824, 1.26GB, CONTENT 488MB
- Tags: xchaix74/supertonic:0.1.3 + :std + :latest, all same ID 4785c8fc9824
- Digest: sha256:4785c8fc98244d32bb97992c536734e6b6d27104931359186cc8e3e0c2499a18, size 856
- Login: xchaix74, Login Succeeded
- GH About: Description Supertonic STD TTS offline CPU owner 100 percent, Website hub.docker.com/r/xchaix74/supertonic, Topics supertonic tts text-to-speech onnx cpu offline openai-compatible malay indonesian

Next Steps
- User verifies cat of 2 CHANGELOG files, then close STD, open FAT when user says so

## [0.1.3] - 07/12/2026 14:08:00 MYT (Monday)

Added
- OGG test evidence PASS, complete 3 owner formats wav + flac + ogg

Changed
- File: std/docs/CHANGELOG-Supertonic.md, Backup: none, append from EOF, Reason: add ogg result that was missing
- File: std/docs/README-Supertonic.md, Backup: none, append from EOF, Reason: fix ogg status from NOT tested to PASS

Fixed
- Problem: in 0.1.2 note ogg was written as NOT tested, Evidence: curl ogg 07/12/2026 14:08 shows 200 OK, Fix: append this correction, do not edit old lines, Test: cat 2 files after append

Removed
- None

Open Issues
- None for formats, 3 owner formats all PASS with timing
- mp3, opus, aac remain not in owner, need ffmpeg outside owner in FAT

Test Evidence - OGG
- Engine: supertonic-3, ONNX CPUExecutionProvider, Docker supertonic-std, Port 8000, Voice M1, speed 1.0, lang en
- Text: Hello, this is a test of the English voice.
- Request: POST /v1/audio/speech, response_format ogg
- Output: /tmp/supertonic-en.ogg, real 1.142s, 28903 bytes
- File: Ogg data, Vorbis audio, mono, 44100 Hz, 86000 bps, created by Xiph.Org libVorbis I
- User heard: male, English, PASS
- Comparison same text: wav 1.091s 282668 bytes, flac 1.436s 101515 bytes, ogg 1.142s 28903 bytes, ogg smallest because Vorbis lossy, flac lossless, wav raw

Next Steps
- User verifies cat of 2 files, then close STD or go to FAT when user says so

## [0.1.2] - 07/12/2026 13:54:00 MYT (Monday)

Added
- Audio Formats section in README, evidence flac vs wav vs opus, footprint evidence, resident memory evidence, ffmpeg FAT plan

Changed
- File: std/docs/README-Supertonic.md, Backup: none, append from EOF, Reason: include all supported audio in notes per user instruction
- File: std/docs/CHANGELOG-Supertonic.md, Backup: none, append from EOF, Reason: record format + footprint + memory + ffmpeg plan

Fixed
- Problem: earlier notes only mentioned wav, not yet recorded flac, ogg, opus FAIL, footprint, resident memory, Fix: append real evidence from audio.py + curl + docker stats, Test: cat 2 files after append
- Problem: misunderstood flac size as 7 KB, Evidence: ls -l /tmp/supertonic-en.flac 101515 bytes, Fix: write correct 101515 bytes = 99 KB, 36 percent of wav 282668 bytes, Test: cat notes

Removed
- None

Open Issues
- ogg NOT tested yet, do not assume PASS until curl ogg with timing exists
- mp3, opus, aac not in owner, need ffmpeg outside owner in FAT
- Resident memory 643.3MiB at idle, almost 1 GB, not yet overhauled for small footprint, that is FAT work

Test Evidence - Formats
- wav EN: real 1.091s, 282668 bytes, RIFF WAVE 16 bit mono 44100 Hz
- flac EN: real 1.436s, 101515 bytes, FLAC 16 bit mono 44.1 kHz 141312 samples
- opus EN: real 0.006s, 173 bytes, JSON error unsupported_response_format, message set response_format to one of: wav, flac, ogg
- Audio.py evidence: _FORMATS wav FLAC OGG only, SUPPORTED_FORMATS = wav, flac, ogg, coerce_response_format None becomes wav

Test Evidence - Footprint
- du -sh: std/assets/ 383M, std/supertonic/ 156K
- docker images: supertonic-std:latest 4785c8fc9824, DISK USAGE 1.26GB, CONTENT SIZE 488MB
- docker stats --no-stream: CPU 0.03 percent, MEM 643.3MiB / 29.91GiB 2.10 percent, PIDS 62, NET 83.1kB / 6.57MB
- docker ps: a84d98f63f14 supertonic-std Up 37 minutes 0.0.0.0:8000->8000/tcp
- docker logs: Started server, Application startup complete, Uvicorn on 0.0.0.0:8000, POST /v1/audio/speech 200 OK many, 1x 400 for ms, no crash

Next Steps
- Test ogg with timing, then append ogg result in CHANGELOG, then close STD or go to FAT when user says so

## [0.1.1] - 07/12/2026 13:47:00 MYT (Monday)

Added
- Language vs time vs engine matrix for 6 main languages, all with real timing from time curl

Changed
- File: std/docs/CHANGELOG-Supertonic.md, Backup: none, append from EOF, Reason: add 6-language timing evidence for future matrix

Fixed
- Problem: earlier TTS tests had no timing, Evidence: ms3 test only recorded size 3184520 bytes without real time, Fix: re-test 6 languages with time curl and record real time, Test: 6 output times below

Removed
- None

Open Issues
- ms still not supported by owner, id remains closest
- Long text will take longer than this short text, this matrix is for short text only

Test Evidence - Matrix Language vs Time vs Engine
- Engine: supertonic-3, ONNX CPUExecutionProvider, Docker supertonic-std, Port 8000, Voice M1, speed 1.0, response_format wav, 44100 Hz mono 16 bit
- en: input Hello, this is a test of the English voice., real 1.091s, output /tmp/supertonic-en.wav 282668 bytes, user heard: male English clear
- de: input Guten Tag, das ist ein Test der deutschen Stimme., real 1.758s, output /tmp/supertonic-de.wav 319532 bytes
- es: input Buenas tardes, esta es una prueba de voz en espanol., real 1.735s, output /tmp/supertonic-es.wav 374828 bytes, user heard: audio good
- fr: input Bonjour, ceci est un test de voix francaise., real 1.695s, output /tmp/supertonic-fr.wav 325676 bytes, user heard: good
- ja: input Konnichiwa, kore wa nihongo no onsei tesuto desu. (romaji), real 1.702s, output /tmp/supertonic-ja.wav 374828 bytes, user heard: sounds like Japanese person
- id: input Selamat petang, ini ujian suara Bahasa Indonesia., real 1.698s, output /tmp/supertonic-id2.wav 387116 bytes, user heard: Indonesian Malay very fluent and clear
- Note: old id file /tmp/supertonic-id.wav 356396 bytes not overwritten, this test uses new name id2

Next Steps
- User verifies cat CHANGELOG after append, then close STD or go to FAT when user says so

## [0.1.0] - 07/12/2026 13:31:00 MYT (Monday)

Added
- STD server supertonic-std on port 8000, model supertonic-3, CPU only
- Docs: std/docs/README-Supertonic.md product description, std/docs/CHANGELOG-Supertonic.md this file

Changed
- File: std/docs/CHANGELOG-Supertonic.md, Backup: none, new file from append EOF, Reason: handover instructed 2 docs notes
- File: std/docs/README-Supertonic.md, Backup: none, new file from append EOF, Reason: handover instructed product description / readme

Fixed
- Problem: placeholder ...add new entry at end... in 2 docs files, Evidence: cat std/docs/CHANGELOG-Supertonic.md and README showed 1 line placeholder, Fix: append correct content below placeholder with append from EOF method, Test: cat 2 files again after append

Removed
- None

Open Issues
- ms not supported by owner, use id as closest, Indonesian accent not standard Malaysian Malay
- Voice cloning from wav not supported by owner, import JSON style_ttl + style_dp only
- Training / adding ms language not supported by owner, inference only, no training script in owner repo

Test Evidence
- Malay small test: transcripts/ms/3.txt, 528 bytes, POST /v1/audio/speech lang id voice M1, output /tmp/supertonic-ms3.wav 3184520 bytes, RIFF WAVE 16 bit mono 44100 Hz, user heard: male Indonesian Malay ok
- Short test id: 356396 bytes, na: 356396 bytes, ms: 400 unsupported_lang
- Config evidence: std/supertonic/config.py SUPPORTED_LANGUAGES 31 + na, DEFAULT_ONNX_PROVIDERS CPUExecutionProvider, MODEL_CONFIGS supertonic-3 revision 724fb5abbf5502583fb520898d45929e62f02c0b
- Routes evidence: std/supertonic/server/routes.py, 6 endpoints, synth_lock, MAX_STYLE_IMPORT_BYTES 1 MiB

Next Steps
- User verifies 2 docs files after append with cat, then close STD or go to FAT when user says so

## 0.1.7 - DC central - 07/12/2026

### Added
- Added supertonic-std service to central docker-compose at /opt/03-ai-heavy/docker-compose.yml.
- Added Traefik route /tts/supertonic-std with stripprefix middleware.
- Added Sablier labels: sablier.enable=true, sablier.group=03-ai-heavy, sablier.ready-after=15s.
- Added central DC port mapping 9154:8000. Host port 9154 decided by user. Internal port 8000 unchanged.
- Added service definition: build context ./supertonic/std, Dockerfile Dockerfile, image xchaix74/supertonic:std, container_name supertonic-std, restart unless-stopped, network ai-network.
- Added environment SUPERTONIC_PORT=8000.

### Changed
- Changed deployment mode from standalone docker run on port 8000 to central docker-compose managed service on port 9154.
- Changed test endpoint from http://127.0.0.1:8000 to http://127.0.0.1:9154 for DC tests.

### Fixed
- Fixed DC test payload: added required field model supertonic-3. Previous payload without model returned 422 Field required.
- Fixed voice name: corrected from en_male to M1. Supertonic voices are M1-M5 and F1-F5 from /app/assets/voice_styles. There is no en_male voice. Language is determined by input text, not by voice name.
- Fixed port assumption: removed assistant-proposed port 9150. User-decided port is 9154.

### Test Evidence - DC central
- docker compose config: supertonic-std published 9154, target 8000, protocol tcp.
- docker compose up -d supertonic-std: Container supertonic-std Started.
- docker ps: 0.0.0.0:9154->8000/tcp, status Up.
- GET http://127.0.0.1:9154/health: 200 OK, {"status":"ok","ready":true,"model":"supertonic-3"}.
- POST http://127.0.0.1:9154/v1/audio/speech with model supertonic-3, input test supertonic dalam docker compose, voice M1, response_format wav: real 0m1.342s, output 265K, file type RIFF (little-endian) data, WAVE audio, Microsoft PCM, 16 bit, mono 44100 Hz. PASS.
- docker exec supertonic-std ls -lh /app/assets: total 383M, folders onnx and voice_styles. Model is baked in image, no volume mount needed for STD.
- docker exec supertonic-std du -sh /app/assets /app/supertonic: 383M /app/assets, 156K /app/supertonic.
- docker exec supertonic-std ls -lh /app/assets/voice_styles: F1.json-F5.json, M1.json-M5.json, total 2.9M. No /v1/voices or /voices endpoint, both return Not Found.

### Open Issues
- FAT not started. Pending user instruction only.
- No volume mount for model in STD. Volume only if FAT needs model swap without rebuild.

### Next Steps
- Commit CHANGELOG 0.1.7 and push to GH main.
- Do not reopen STD except critical bug.

## 0.1.8 - DH sync latest with std - 07/12/2026

### Added
- No new code. Docs only for DH tag sync.

### Changed
- Changed DH tag latest to follow STD current image after DC rebuild.

### Fixed
- Fixed DH tag divergence after DC rebuild: std was new digest, latest was still old digest.
- Fixed by retagging: docker tag xchaix74/supertonic:std xchaix74/supertonic:latest, then docker push xchaix74/supertonic:latest.

### Test Evidence - DH
- Before sync: std c594d245a2b0, latest 4785c8fc9824, 0.1.3 4785c8fc9824.
- After sync: std c594d245a2b0, latest c594d245a2b0, 0.1.3 4785c8fc9824.
- DH push latest: digest sha256:c594d245a2b025a29efb2146caf6b0edfac730e2567ff547feb5cf3b990ba9da, size 856.
- docker images xchaix74/supertonic: std + latest both 1.26GB DISK USAGE, 488MB CONTENT SIZE, ID c594d245a2b0.
- Tag 0.1.3 kept frozen at 4785c8fc9824, digest sha256:4785c8fc98244d32bb97992c536734e6b6d27104931359186cc8e3e0c2499a18. Do not retag 0.1.3.
- Reason for new digest: DC rebuild produced new layers even though size stayed 1.26GB / 488MB.

### Open Issues
- FAT not started. Pending user instruction only.
- STD closed except critical bug.

### Next Steps
- Commit CHANGELOG 0.1.8 and push to GH main.
- Do not push 0.1.3 again. 0.1.3 stays frozen.
