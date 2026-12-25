# What Happened to the Jews of Nowa Slupia?

A family history site about a 2003 trip to Nowa Słupia, Poland, published at
<https://juliakm.com/nowaslupiaproject/>.

- `index.html`, `img/`, `media/` – the published page, photos, video and recordings.
- `research/original.html` – the page before the December 2026 additions.
- `research/people.py` – the people list and its sources. Writes `people.csv` and `people.json`.
- `research/build_maps.py research/geo` – draws the maps from OpenStreetMap and Natural Earth files in `research/geo`.
- `research/history.html` – the What happened section.
- `research/about_links.html` – This project, Links and Contact. Edit it, then rebuild.
- `research/build_page.py` – builds `index.html` from the files above.
- `research/transcribe.py LANG FILE...` – local transcription (use `pl` for Polish, `auto` to detect).
- `research/joanna.json` – the video's transcript, checked across two speech models and tidied by hand. The raw output is `research/video/joanna-raw.json`.
- `research/extract_audio.py IN OUT.wav` – gets the sound out of a video.
- `research/clean_audio.py IN OUT.mp3 START END` – trims a recording and evens out its noise and loudness to match the others. Hans's 2026 recording starts 2.6 seconds into the original.
- `research/hans.json` – Hans's transcript; `research/audio/hans-wave.json` – the waveform for his player.
- `norman.html` – Norman's July 2003 reflection. Edit its text in `research/norman.html`, then rebuild.
- `archive/` – the original Flash-era project, including the source video `archive/video.flv`.

Run the scripts from the repository root with a local Python environment (`.venv/bin/python`).
