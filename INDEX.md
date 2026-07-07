# Repository Structure and Index

This repository is the public research-software artifact for the HCII 2026 paper:

Gittens, C.L., Loebel, J.M. (2026). *An AI-Assisted Toolchain for Auditing Older-Adult Digital Inclusion Across Government Websites and Instagram: A Barbados Case Study*. In: Gao, Q., Zhou, J. (eds) *Human Aspects of IT for the Aged Population. HCII 2026*. Lecture Notes in Computer Science, vol. 16735. Springer, Cham. <https://doi.org/10.1007/978-3-032-30421-6_5>

## Documentation

- [`README.md`](README.md): public landing page, installation, workflow, data-handling guidance, and citation.
- [`PAPER.md`](PAPER.md): final publication metadata, abstract, research questions, and repository role.
- [`RESEARCH.md`](RESEARCH.md): methodology background, persona/rubric framing, reproducibility notes, and limitations.
- [`CONTRIBUTING.md`](CONTRIBUTING.md): contribution workflow and data hygiene expectations.
- [`RELEASE.md`](RELEASE.md): release notes and maintainer checklist for public GitHub publication.

## Scripts

- [`bb-scrape.py`](bb-scrape.py): collects public Instagram post artifacts.

  ```bash
  python3 bb-scrape.py --username <handle> --output-dir ./instagram_downloads
  ```

- [`ocr_images.py`](ocr_images.py): extracts image text with `ocrmac` and writes `.txt` sidecars.

  ```bash
  python3 ocr_images.py --input-dir ./instagram_downloads/<profile>
  ```

- [`process-videos.sh`](process-videos.sh): extracts audio with `ffmpeg`, transcribes with `whisper.cpp`, and writes `.txt` sidecars.

  ```bash
  ./process-videos.sh --input-dir ./instagram_downloads/<profile> \
    --whisper-model ./models/ggml-base.en.bin \
    --whisper-cli ./whisper-cli
  ```

- [`dir_to_json.py`](dir_to_json.py): compiles captions, media references, OCR text, and ASR text into a JSON corpus.

  ```bash
  python3 dir_to_json.py ./instagram_downloads/<profile> --output ./corpus.json
  ```

## Metadata and Configuration

- [`CITATION.cff`](CITATION.cff): GitHub citation metadata with our preferred citation to the accompanying HCII 2026 paper.
- [`paper.bib`](paper.bib): BibTeX entry for the Springer chapter.
- [`LICENSE`](LICENSE): MIT License.
- [`requirements.txt`](requirements.txt): runtime Python dependencies with a macOS-only marker for `ocrmac`.
- [`setup.py`](setup.py): package metadata and installable script declarations.
- [`pyproject.toml`](pyproject.toml): Python build-system requirements for modern pip/build tooling.
- [`.github/workflows/tests.yml`](.github/workflows/tests.yml): CI checks for maintained Python versions.
- [`.gitignore`](.gitignore): excludes local environments, generated scrape outputs, transcriptions, corpora, and temporary audio/log files.

## Generated Output Layout

Generated data should stay outside version control. A local run typically produces:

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

## Quick Reference

| Task | Command or file |
|------|-----------------|
| Read the project overview | [`README.md`](README.md) |
| Read publication metadata | [`PAPER.md`](PAPER.md) |
| Read methodology details | [`RESEARCH.md`](RESEARCH.md) |
| Install runtime dependencies | `python3 -m pip install -r requirements.txt` |
| Install development dependencies | `python3 -m pip install -e ".[dev]"` |
| Scrape Instagram | `python3 bb-scrape.py --help` |
| Extract image text | `python3 ocr_images.py --help` |
| Transcribe videos | `./process-videos.sh --help` |
| Compile corpus JSON | `python3 dir_to_json.py --help` |
| Cite this work | [`CITATION.cff`](CITATION.cff) or [`paper.bib`](paper.bib) |

## Repository

- Source: <https://github.com/jmloebel/ai-assisted-digital-inclusion-audit-toolchain>
- Paper DOI: <https://doi.org/10.1007/978-3-032-30421-6_5>
- License: MIT
