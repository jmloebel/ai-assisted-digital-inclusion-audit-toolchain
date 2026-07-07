# AI-Assisted Digital Inclusion Audit Toolchain

Research software accompanying the HCII 2026 publication:

> Gittens, C.L., Loebel, J.M. (2026). An AI-Assisted Toolchain for Auditing Older-Adult Digital Inclusion Across Government Websites and Instagram: A Barbados Case Study. In: Gao, Q., Zhou, J. (eds) *Human Aspects of IT for the Aged Population. HCII 2026*. Lecture Notes in Computer Science, vol. 16735. Springer, Cham. <https://doi.org/10.1007/978-3-032-30421-6_5>

This repository contains the reproducible scripts used for the paper's audit-oriented pipeline. The toolchain collects public Instagram post artifacts, enriches image and video media with OCR and offline speech-to-text derivatives, and compiles traceable JSON corpora for subsequent digital-inclusion analysis.

## What This Repository Contains

- `bb-scrape.py`: downloads public Instagram post metadata, captions, and media into inspectable per-post folders.
- `ocr_images.py`: extracts text from images with `ocrmac` on macOS and writes `.txt` sidecars.
- `process-videos.sh`: extracts audio with `ffmpeg`, transcribes it with `whisper.cpp`, and writes `.txt` sidecars.
- `dir_to_json.py`: compiles scraped captions, media references, OCR text, and ASR text into one JSON corpus.
- `PAPER.md`, `RESEARCH.md`, `CITATION.cff`, and `paper.bib`: publication metadata, methodology context, and citation files.

Raw downloaded media and derived corpora are not included in the repository. Generated scrape/enrichment outputs are ignored by default to avoid accidental redistribution of third-party media.

## Research Context

The accompanying paper presents an AI-assisted audit method for tracing strategy-practice alignment across:

1. policy and strategy claims about digital inclusion,
2. government websites as citizen-facing service interfaces, and
3. official Instagram communication as everyday public outreach.

The Barbados case study uses multimodal enrichment:

```text
analysis_text = caption + OCR(image_text) + ASR(video_transcript)
```

This reduces caption-only bias when public information is embedded in poster images or spoken video.

## Requirements

- Python 3.10 or newer
- `requests` for Instagram collection
- macOS with `ocrmac` for the included OCR script
- `ffmpeg` for audio extraction from video
- `whisper.cpp` and a local Whisper model for offline ASR

Install the Python dependencies:

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install --upgrade pip
python3 -m pip install -r requirements.txt
```

On non-macOS systems, `ocrmac` is skipped by the platform marker in `requirements.txt`. Use a local OCR alternative or adapt `ocr_images.py` if you need OCR outside macOS.

## Workflow

### 1. Scrape a Public Instagram Profile

```bash
python3 bb-scrape.py --username <instagram_username> --output-dir ./instagram_downloads
```

Useful options:

- `--start-date YYYY-MM-DD` and `--end-date YYYY-MM-DD` set the collection window.
- `--instagram-app-id` and `--instagram-doc-id` override Instagram web API identifiers.
- `INSTAGRAM_APP_ID` and `INSTAGRAM_DOCUMENT_ID` can provide those identifiers via environment variables.

Instagram web endpoints change over time. If requests fail, inspect current Instagram web requests in a browser and provide updated IDs through the options above.

### 2. Extract Text from Images

```bash
python3 ocr_images.py --input-dir ./instagram_downloads/<profile>
```

By default, OCR output is written next to each image as `image.txt` or `media_0.txt`, which lets `dir_to_json.py` link media to its extracted text. Use `--output-dir` only when you intentionally want a separate mirrored OCR directory.

### 3. Transcribe Videos

```bash
./process-videos.sh \
  --input-dir ./instagram_downloads/<profile> \
  --whisper-model ./models/ggml-base.en.bin \
  --whisper-cli ./whisper-cli
```

By default, ASR output is written next to each video as `video.txt` or `media_0.txt`. If `--output-dir` is supplied, the script mirrors the input directory structure under that output directory.

### 4. Compile the Corpus JSON

```bash
python3 dir_to_json.py ./instagram_downloads/<profile> --output ./corpus.json
```

The JSON file contains post IDs, captions, timestamps, media filenames, media types, and linked OCR/ASR text. This file is the handoff point for tagging, sampling, rubric scoring, and cross-layer audit analysis.

## Output Layout

```text
instagram_downloads/
└── profile_name/
    ├── YYYY-MM-DD_HH-MM-SS_POSTID_SHORTCODE/
    │   ├── caption.txt
    │   ├── image.jpg
    │   ├── image.txt
    │   ├── video.mp4
    │   └── video.txt
    └── profile_name.json
```

## Ethics and Data Handling

The toolchain is intended for research audits of public institutional communication. Before collecting or sharing data, review the relevant platform terms, legal basis, ethics approval, and copyright constraints for your project. Prefer sharing derived indicators, code, parameter files, and documentation rather than redistributing downloaded media.

Record the account set, date window, software versions, model names, OCR/ASR coverage rates, and known failure modes for reproducibility.

## Repository Metadata

- Paper DOI: <https://doi.org/10.1007/978-3-032-30421-6_5>
- Source repository: <https://github.com/jmloebel/ai-assisted-digital-inclusion-audit-toolchain>
- License: MIT
- Citation files: [`CITATION.cff`](CITATION.cff) and [`paper.bib`](paper.bib)

## Citation

If you use this repository, cite the accompanying HCII 2026 publication:

```bibtex
@inproceedings{GittensLoebel2026AIAssistedToolchain,
  author = {Gittens, Curtis L. and Loebel, Jens-Martin},
  editor = {Gao, Qin and Zhou, Jia},
  title = {An AI-Assisted Toolchain for Auditing Older-Adult Digital Inclusion Across Government Websites and Instagram: A Barbados Case Study},
  booktitle = {Human Aspects of IT for the Aged Population. HCII 2026},
  series = {Lecture Notes in Computer Science},
  volume = {16735},
  publisher = {Springer},
  address = {Cham},
  year = {2026},
  doi = {10.1007/978-3-032-30421-6_5},
  url = {https://doi.org/10.1007/978-3-032-30421-6_5}
}
```

## License

This project is released under the MIT License. See [`LICENSE`](LICENSE).
