# studymaps-audio

Audio for the StudyMap Bible app (studymaps.org/app). Everything in `audio/` is published to
**https://studymaps.org/audio/** by the workflow `.github/workflows/deploy-audio.yml` (FTPS to InMotion).

The app code and the verse timings stay in the main repository `stephanetibi/studymaps.org`
(`app/books/<book>/timing_<LANG>.json`); this repository holds only the sound files.

## Layout

    audio/<book>/<LANG>/<book>_<CH>_<LANG>.mp3     e.g. audio/genesis/EN/genesis_01_EN.mp3

- `<book>`: lower-case English book name as in the app (`genesis`, `philippians`...).
- `<CH>`: two digits (three for Psalms).
- One mp3 per chapter, mono, 64 kbps. Verses joined with 0.6 s of silence; the timing file gives each verse's start and end.

## Sources

- EN (base version): NaturalReader commercial, voice Christopher, speed 1.0, NAT English from the book's
  Nazarene Master. Per-verse files, batch texts and respellings are kept on Stéphane's Mac in
  `Nazarene Translation/NN_Book/Audio/<LANG>/`.

## Size

GitHub repositories should stay well under a few GB. One language for the whole Bible at 64 kbps mono is
about 2.3 GB, so later languages may get their own repository (studymaps-audio-fr ...).

## Palestinian Arabic sentences of studymaps.org/languages (24 Dec 2026)

    audio/languages/arp/<key>.mp3      key = first 12 hex digits of sha1(sentence, spaces made single)

- All example sentences of the Palestinian Arabic dictionary and all Palestinian Arabic story lines (12,742 sentences).
- NaturalReader commercial, Gemini voice Sulafat, speed 1.00x, with a speaking instruction (Speech Prompt, Custom):
  "Speak in colloquial Palestinian Arabic as spoken in Jerusalem, with a natural Palestinian accent: qaf pronounced as
  a glottal stop, no Standard Arabic case endings or nunation, relaxed and friendly everyday pace, clear for language learners."
- tools/arp_batches.py <studymaps.org/languages/data> writes tts_text/languages/arp/ARP_Bnnn.txt (100 lines) and
  manifest_ARP.tsv, skipping sentences already recorded; tools/process_arp.py ARPBnnn.zip... trims the silences and writes
  mono 24 kHz 48 kbps files. The list of keys goes to studymaps.org tools/lang_db/arp_aud.txt (the build copies it to
  languages/data/arp/aud.json); a sentence without a recording is read by the device's voice.
- New or corrected sentences: run arp_batches.py again (only the new ones come out), record, process, update arp_aud.txt.
