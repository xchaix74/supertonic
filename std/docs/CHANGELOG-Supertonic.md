...tambah entri baharu di hujung...

[0.1.0] — 07/12/2026 13:31:00 MYT (Isnin)
Ditambah
- STD server supertonic-std on port 8000, model supertonic-3, CPU only
- Docs: std/docs/README-Supertonic.md product description, std/docs/CHANGELOG-Supertonic.md this file
Diubah
- Fail: std/docs/CHANGELOG-Supertonic.md, Backup: tiada, fail baharu dari append EOF, Sebab: handover arahkan 2 nota docs
- Fail: std/docs/README-Supertonic.md, Backup: tiada, fail baharu dari append EOF, Sebab: handover arahkan product description / readme
Dibetulkan
- Masalah: placeholder ...tambah entri baharu di hujung... dalam 2 fail docs, Bukti log: cat std/docs/CHANGELOG-Supertonic.md dan README tunjuk 1 baris placeholder, Fix: append isi betul di bawah placeholder dengan kaedah append dari EOF, Ujian: cat semula 2 fail lepas append
Dibuang
- Tiada
Isu Terbuka
- ms tidak disokong owner, guna id sebagai paling dekat, aksen Indonesia bukan Melayu Malaysia baku
- Voice cloning dari wav tidak disokong owner, import JSON style_ttl + style_dp sahaja
- Training / tambah bahasa ms tidak disokong owner, inference sahaja, tiada skrip training dalam repo owner
Bukti Ujian
- Malay small test: transcripts/ms/3.txt, 528 bytes, POST /v1/audio/speech lang id voice M1, output /tmp/supertonic-ms3.wav 3184520 bytes, RIFF WAVE 16 bit mono 44100 Hz, user dengar: Melayu Indonesia lelaki ok
- Short test id: 356396 bytes, na: 356396 bytes, ms: 400 unsupported_lang
- Config bukti: std/supertonic/config.py SUPPORTED_LANGUAGES 31 + na, DEFAULT_ONNX_PROVIDERS CPUExecutionProvider, MODEL_CONFIGS supertonic-3 revision 724fb5abbf5502583fb520898d45929e62f02c0b
- Routes bukti: std/supertonic/server/routes.py, 6 endpoints, synth_lock, MAX_STYLE_IMPORT_BYTES 1 MiB
Langkah Seterusnya
- User sahkan 2 fail docs lepas append dengan cat, lepas tu tutup STD atau terus ke FAT bila user kata sahaja

[0.1.1] — 07/12/2026 13:47:00 MYT (Isnin)
Ditambah
- Matriks language vs time vs engine untuk 6 bahasa utama, semua dengan timing real dari time curl
Diubah
- Fail: std/docs/CHANGELOG-Supertonic.md, Backup: tiada, append dari EOF, Sebab: tambah bukti timing 6 bahasa untuk matriks akan datang
Dibetulkan
- Masalah: ujian TTS sebelum ni tiada timing, Bukti log: ujian ms3 hanya rekod saiz 3184520 byte tanpa real time, Fix: ulang uji 6 bahasa dengan time curl dan rekod real, Ujian: 6 output time di bawah
Dibuang
- Tiada
Isu Terbuka
- ms masih tidak disokong owner, id kekal paling dekat
- Teks panjang akan ambil masa lebih lama dari teks pendek ini, matriks ini hanya untuk teks pendek
Bukti Ujian — Matriks Language vs Time vs Engine
- Engine: supertonic-3, ONNX CPUExecutionProvider, Docker supertonic-std, Port 8000, Voice M1, speed 1.0, response_format wav, 44100 Hz mono 16 bit
- en: input Hello, this is a test of the English voice., real 1.091s, output /tmp/supertonic-en.wav 282668 bytes, user dengar: lelaki English clear
- de: input Guten Tag, das ist ein Test der deutschen Stimme., real 1.758s, output /tmp/supertonic-de.wav 319532 bytes
- es: input Buenas tardes, esta es una prueba de voz en espanol., real 1.735s, output /tmp/supertonic-es.wav 374828 bytes, user dengar: audio bagus
- fr: input Bonjour, ceci est un test de voix francaise., real 1.695s, output /tmp/supertonic-fr.wav 325676 bytes, user dengar: bagus
- ja: input Konnichiwa, kore wa nihongo no onsei tesuto desu. (romaji), real 1.702s, output /tmp/supertonic-ja.wav 374828 bytes, user dengar: bunyi macam orang Jepun
- id: input Selamat petang, ini ujian suara Bahasa Indonesia., real 1.698s, output /tmp/supertonic-id2.wav 387116 bytes, user dengar: Melayu Indonesia sangat fasih dan clear
- Nota: fail id lama /tmp/supertonic-id.wav 356396 bytes tidak ditimpa, ujian ini guna nama baharu id2
Langkah Seterusnya
- User sahkan cat CHANGELOG lepas append, lepas tu tutup STD atau terus ke FAT bila user kata sahaja

[0.1.2] — 07/12/2026 13:54:00 MYT (Isnin)
Ditambah
- Bahagian Audio Formats dalam README, bukti flac vs wav vs opus, bukti footprint, bukti memory resident, plan ffmpeg FAT
Diubah
- Fail: std/docs/README-Supertonic.md, Backup: tiada, append dari EOF, Sebab: masukkan semua supported audio dalam nota ikut arahan user
- Fail: std/docs/CHANGELOG-Supertonic.md, Backup: tiada, append dari EOF, Sebab: rekod format + footprint + memory + ffmpeg plan
Dibetulkan
- Masalah: nota sebelum ni hanya sebut wav, belum rekod flac, ogg, opus FAIL, footprint, memory resident, Fix: append bukti sebenar dari audio.py + curl + docker stats, Ujian: cat 2 fail lepas append
- Masalah: salah faham saiz flac 7 KB, Bukti log: ls -l /tmp/supertonic-en.flac 101515 bytes, Fix: tulis betul 101515 bytes = ~99 KB, ~36 percent dari wav 282668 bytes, Ujian: cat nota
Dibuang
- Tiada
Isu Terbuka
- ogg BELUM diuji, jangan anggap PASS selagi belum ada curl ogg dengan timing
- mp3, opus, aac tiada dalam owner, perlu ffmpeg luar owner dalam FAT
- Memory resident 643.3MiB masa idle, hampir 1 GB, belum overhaul untuk footprint kecil, itu kerja FAT
Bukti Ujian — Formats
- wav EN: real 1.091s, 282668 bytes, RIFF WAVE 16 bit mono 44100 Hz
- flac EN: real 1.436s, 101515 bytes, FLAC 16 bit mono 44.1 kHz 141312 samples
- opus EN: real 0.006s, 173 bytes, JSON error unsupported_response_format, mesej set response_format to one of: wav, flac, ogg
- Audio.py bukti: _FORMATS wav FLAC OGG sahaja, SUPPORTED_FORMATS = wav, flac, ogg, coerce_response_format None jadi wav
Bukti Footprint
- du -sh: std/assets/ 383M, std/supertonic/ 156K
- docker images: supertonic-std:latest 4785c8fc9824, DISK USAGE 1.26GB, CONTENT SIZE 488MB
- docker stats --no-stream: CPU 0.03 percent, MEM 643.3MiB / 29.91GiB 2.10 percent, PIDS 62, NET 83.1kB / 6.57MB
- docker ps: a84d98f63f14 supertonic-std Up 37 minutes 0.0.0.0:8000->8000/tcp
- docker logs: Started server, Application startup complete, Uvicorn on 0.0.0.0:8000, POST /v1/audio/speech 200 OK banyak, 1x 400 untuk ms, tiada crash
Langkah Seterusnya
- Uji ogg dengan timing, lepas tu append hasil ogg dalam CHANGELOG, baru tutup STD atau terus ke FAT bila user kata sahaja

[0.1.3] — 07/12/2026 14:08:00 MYT (Isnin)
Ditambah
- Bukti ujian ogg PASS, lengkap 3 format owner wav + flac + ogg
Diubah
- Fail: std/docs/CHANGELOG-Supertonic.md, Backup: tiada, append dari EOF, Sebab: tambah hasil ogg yang tertinggal
- Fail: std/docs/README-Supertonic.md, Backup: tiada, append dari EOF, Sebab: betulkan status ogg dari BELUM diuji ke PASS
Dibetulkan
- Masalah: dalam nota 0.1.2 ogg ditulis BELUM diuji, Bukti log: curl ogg 07/12/2026 14:08 tunjuk 200 OK, Fix: append pembetulan ini, jangan edit baris lama, Ujian: cat 2 fail lepas append
Dibuang
- Tiada
Isu Terbuka
- Tiada untuk formats, 3 format owner semua dah PASS dengan timing
- mp3, opus, aac kekal tiada dalam owner, perlu ffmpeg luar owner dalam FAT
Bukti Ujian — OGG
- Engine: supertonic-3, ONNX CPUExecutionProvider, Docker supertonic-std, Port 8000, Voice M1, speed 1.0, lang en
- Teks: Hello, this is a test of the English voice.
- Request: POST /v1/audio/speech, response_format ogg
- Output: /tmp/supertonic-en.ogg, real 1.142s, 28903 bytes
- File: Ogg data, Vorbis audio, mono, 44100 Hz, ~86000 bps, created by Xiph.Org libVorbis I
- User dengar: lelaki, English, PASS
- Perbandingan teks sama: wav 1.091s 282668 bytes, flac 1.436s 101515 bytes, ogg 1.142s 28903 bytes, ogg paling kecil sebab Vorbis lossy, flac lossless, wav mentah
Langkah Seterusnya
- User sahkan cat 2 fail, lepas tu tutup STD atau terus ke FAT bila user kata sahaja
