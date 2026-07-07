# Paper Information

## Full Citation

Gittens, C.L., Loebel, J.M. (2026). An AI-Assisted Toolchain for Auditing Older-Adult Digital Inclusion Across Government Websites and Instagram: A Barbados Case Study. In: Gao, Q., Zhou, J. (eds) *Human Aspects of IT for the Aged Population. HCII 2026*. Lecture Notes in Computer Science, vol. 16735. Springer, Cham. <https://doi.org/10.1007/978-3-032-30421-6_5>

## Publication Metadata

- **Title**: An AI-Assisted Toolchain for Auditing Older-Adult Digital Inclusion Across Government Websites and Instagram: A Barbados Case Study
- **Authors**: Curtis L. Gittens; Jens-Martin Loebel
- **Venue**: HCI International 2026
- **Book**: Human Aspects of IT for the Aged Population. HCII 2026
- **Editors**: Qin Gao; Jia Zhou
- **Series**: Lecture Notes in Computer Science
- **Volume**: 16735
- **Publisher**: Springer, Cham
- **Year**: 2026
- **DOI**: <https://doi.org/10.1007/978-3-032-30421-6_5>

## Affiliations

- **Curtis L. Gittens**
  - The University of the West Indies Cave Hill Campus
  - Bridgetown, Barbados
  - ORCID: <https://orcid.org/0000-0001-9481-4125>

- **Jens-Martin Loebel**
  - Magdeburg-Stendal University of Applied Sciences
  - Magdeburg, Germany
  - ORCID: <https://orcid.org/0000-0002-8960-1042>

## Abstract

We present an AI-assisted, audit-oriented toolchain for tracing strategy-practice alignment for older-adult inclusion across policy texts, ministry websites, and multimodal Instagram content. The pipeline enriches social media data via OCR and offline speech-to-text to reduce caption-only modality bias. We combine corpus-scale indicators with older-adult-centered persona evaluations grounded in an evidence-based accessibility rubric to assess clarity, cognitive load, navigation, and support scaffolding across channels. A proof-of-concept case study of Barbados (20 ministry websites; 27 Instagram accounts; 2025 corpus) reveals systematic mismatches: digital discourse concentrates on portals and skills while rights and access framings are rare, and older adults are less visible and less supported than youth-oriented audiences. We report the outputs as an audit demonstration rather than a comprehensive evaluation of government effectiveness, providing a reproducible method to surface where inclusion commitments are present, absent, or not actionable for older adults.

## Keywords

- Digital inclusion
- Older adults
- Digital government
- Social media
- Multimodal analysis
- Strategy-practice audit
- Accessibility
- HCI and aging

## Research Questions

1. **RQ1**: What mismatches emerge between strategy-level inclusion claims and observable practice on government websites and official Instagram communications?
2. **RQ2**: How are older adults framed in policy texts, programme descriptions, and everyday official Instagram communication?
3. **RQ3**: Under older-adult personas, how actionable and supportive are websites and Instagram communications relative to inclusion commitments?

## Case Study Context

- **Location**: Barbados
- **Temporal Window**: 2025 calendar year
- **Websites Audited**: 20 ministry websites
- **Instagram Accounts**: 27 government-related accounts
- **Posts Analyzed**: 9,581 posts; 8,392 unique post IDs due to cross-posting
- **Media Files**: 23,454 total; 3,656 videos and 19,798 images

## Methodological Contributions

1. **Multimodal Audit Pipeline**: OCR and ASR enrichment reduce caption-only bias in social media analysis.
2. **Evidence-Based Personas**: Four older-adult personas represent distinct usability risk profiles from aging and accessibility literature.
3. **Dual-Layer Rubrics**: Website and Instagram rubrics assess older-adult actionability across different interaction settings.
4. **Traceable Intermediates**: Raw-first persistence and sidecar derivatives support post-level error analysis and audit traceability.

## Scope and Limitations

- Persona evaluations are heuristic screenings, not live participant studies.
- Rule-based tagging requires manual validation, especially for ambiguous cases.
- The Instagram corpus is a single-year snapshot.
- Instagram is only one public communication channel; fuller validation should triangulate other outreach modes.
- OCR and ASR reduce modality bias but introduce extraction errors that should be reported with coverage rates.
- The audit addresses observable practice, not government budgets, back-end performance, or implementation fidelity.

## Repository Role

This repository is the public research-software artifact for the HCII 2026 chapter. It contains the collection, enrichment, and corpus-compilation scripts needed to reproduce the toolchain workflow, but it does not include raw downloaded media.

For method details, see [`RESEARCH.md`](RESEARCH.md). For machine-readable citation metadata, see [`CITATION.cff`](CITATION.cff) and [`paper.bib`](paper.bib).
