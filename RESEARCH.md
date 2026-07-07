# Research Context and Methodology

This document provides background on the research methodology underlying the toolchain. For full details, refer to the peer-reviewed HCII 2026 publication in *Human Aspects of IT for the Aged Population*, Lecture Notes in Computer Science, vol. 16735: <https://doi.org/10.1007/978-3-032-30421-6_5>.

## Research Questions

The audit approach addresses three core research questions:

1. **RQ1**: What mismatches emerge between strategy-level inclusion claims and observable practice on government websites and official Instagram communications?
2. **RQ2**: How are older adults framed in policy texts, programme descriptions, and everyday official Instagram communication?
3. **RQ3**: Under older-adult personas, how actionable and supportive are websites and Instagram communications relative to inclusion commitments?

## Methodology Overview

### Three-Layer Corpus Architecture

The toolchain operates across three layers of digital inclusion evidence:

1. **Policy/Strategy Layer (Claims)**
   - Official policy documents outlining digital transformation goals
   - Explicit statements about inclusion targets (e.g., older adults)
   - Define the normative baseline for comparison

2. **Practice Layer: Government Websites (Service Interfaces)**
   - Ministry/department websites serving as citizen-facing entry points
   - Service discovery and information-seeking interfaces
   - Evaluated via older-adult personas for usability

3. **Practice Layer: Social Media (Public Communication)**
   - Official government Instagram accounts
   - Announcements, promotional posts, calls to action
   - Multimodal content: captions, embedded images, and video

### Multimodal Enrichment

A key innovation is multimodal extraction to reduce caption-only bias:

```
analysis_text = caption + OCR(image_text) + ASR(video_transcript)
```

This canonical representation enables uniform tagging and sampling across post types, ensuring that procedural details embedded in poster images or spoken video are not systematically undercounted.

## Audit Approach

### Evidence-Based Personas

The audit uses four older-adult personas synthesized from peer-reviewed literature:

- **Margaret**: Easily overwhelmed by clutter; forgets prior steps; becomes anxious after errors. (Based on research on mild cognitive impairment)
- **Elaine**: Values social connection; tolerant of friction if interaction feels welcoming; disengages when disorganized. (Based on older adults in moderated social groups)
- **Hans**: Technology-interested but frustrated when navigation violates mental models; subtle breakdowns in wayfinding. (Based on web-usability impacts of mild cognitive impairment)
- **Robert**: Cognitively intact but slowed by visual strain and inefficient navigation; abandons demanding sites. (Based on general older-adult web usability findings)

Each persona represents a distinct usability risk profile documented in the aging and accessibility literature.

### Usability Rubrics

#### Website Rubric

Derived from Chiriboga-Casanova et al. (2025), a systematic review on web accessibility for older adults. Dimensions include:

- **Visual Clarity & Comfort**: Typography, contrast, spacing
- **Navigation & Orientation**: Menu clarity, hierarchy, search, discoverability
- **Interaction Burden**: Tap targets, form affordances, media controls
- **Readability & Language**: Sentence structure, jargon, cognitive load
- **Error Recovery**: Error messages, correction guidance, undo capability
- **Help & Contactability**: Support channels, step-by-step instructions, offline options
- **Media Control**: Video/audio playback, captions, transcript availability
- **Trust & Safety Signals**: Security indicators, clear authorship, recency markers

#### Instagram Rubric

Adapted for feed-based, gesture-driven interaction. Dimensions include:

- (A) **Visual/Physical Comfort**: Typography, layout density, color contrast, gesture demands
- (B) **Cognitive Load & Clarity**: Message clarity, information architecture, procedural transparency
- (C) **Orientation & Finding Information**: Content hierarchy, searchability, consistency
- (D) **Emotional Experience & Social Presence**: Tone, representation, welcoming language
- (E) **Trust/Help & Task-Confidence**: Clear calls-to-action, explicit next steps, support availability

## Corpus Tagging and Analysis

Posts are classified and tagged according to:

### Digital Substantiveness

- **Digital-substantive**: Posts that meaningfully discuss digital services, skills, rights, or access
- **Digital-link-only**: Posts containing a link or generic pointer without actionable content

### Inclusion Pillars

Strategy documents typically emphasize multiple pillars of digital inclusion:

- **Services/Portals**: Digital government platforms, registration, transactions
- **Skills/Training**: Digital literacy, upskilling, employability
- **Rights**: Digital participation as a right; equitable access
- **Connectivity/Access**: Infrastructure, device access, affordability

Posts are tagged for which pillars they address.

### Audience Mentions

Explicit references to target populations:

- **Older adults/Seniors**: Keywords like "seniors," "retirees," "aged," "60+," "50+"
- **Youth/Students**: Keywords like "youth," "students," "young people"
- **Persons with disabilities**: References to disability, accessible formats
- **General/Unspecified**: Posts addressing the broad public

### Support Scaffolding

Indicators of actionable guidance and inclusive design:

- **Step-by-step guidance**: Procedural instructions (e.g., "follow the prompts," "click register")
- **Offline alternatives**: Non-digital options (telephone, in-person, mail)
- **Accessibility formats**: Captions, transcripts, sign language, large text
- **Explicit support**: Help links, FAQ, contact channels, examples

## Analysis Workflow

1. **Raw Collection**: Posts collected via cursor-based pagination; stored with metadata, caption, and media
2. **Multimodal Enrichment**: OCR extraction from images; ASR from video; stored as sidecar `.txt` files
3. **Consolidation**: Directory-to-JSON compilation produces machine-readable corpus with per-post artifacts
4. **Tagging & Filtering**: Posts classified by digital substantiveness and tagged for pillars, audiences, and scaffolding
5. **Persona Evaluation**: Websites and Instagram profiles evaluated through persona walkthroughs using structured rubrics
6. **Alignment Audit**: Cross-layer comparison of policy claims (layer 1) to website usability (layer 2) and social media visibility/actionability (layer 3)
7. **Synthesis**: Mismatch patterns (pillar contraction, audience skew, support gaps, rights-to-skills displacement) reported as alignment indicators

## Reproducibility and Auditability

### Traceability

- All posts stored as inspectable artifacts (caption + media) with adjacent OCR/ASR derivatives
- Findings can be traced back to post identifiers and source evidence
- Intermediate JSON corpus enables error analysis and manual validation

### Documentation

Reproducible deployments should record:

- Account set (list of handles/account IDs)
- Time window (date range of posts)
- Processing parameters (OCR language, ASR model, tagging patterns)
- Software versions (Python, library versions, CLI arguments)
- Coverage rates (successful OCR/ASR extractions; failure modes)

### Validation

- Intercoder reliability checks for manual tagging
- Spot-checks of OCR/ASR quality (especially for edge cases)
- Persona walkthrough sanity checks (ensure rubric scores match observed interface features)
- Cross-layer coherence checks (ensure policy/practice mismatches are reported with evidence)

## Limitations

1. **Persona Evaluations**: Simulated via structured prompting rather than live participant sessions; treated as heuristic screening, not ground truth
2. **Computational Tagging**: Rule-based tagging requires manual validation; edge cases and ambiguous categories should be reported
3. **Temporal Slicing**: Single-year Instagram snapshot can over-represent sector-specific activity; longitudinal extensions support trend analysis
4. **Channel Coverage**: Instagram is one channel; a fuller validation would triangulate other government communication (radio, print, outreach, call centers)
5. **OCR/ASR Noise**: Multimodal extraction reduces modality bias but introduces transcription errors, especially for stylized fonts or poor audio; coverage rates should be reported
6. **Program Fidelity**: Audit measures observable practice (websites and public communication), not implementation fidelity, budget allocation, or back-end service performance

## Extensions and Adaptations

The toolchain is designed to be extensible:

- **Multi-channel audits**: Extend to Twitter/X, Facebook, TikTok, YouTube, email newsletters
- **Longitudinal analysis**: Apply across multiple years to detect trends
- **Multi-language support**: Adapt OCR/ASR and tagging patterns for non-English contexts
- **Domain-specific rubrics**: Customize personas and rubrics for other vulnerable populations or service domains
- **Automated reporting**: Generate audit dashboards and comparison visualizations across time/channels
- **Enhanced image analysis**: Add vision-capable model for descriptive text on visually rich media

## References

This audit methodology draws on:

- **Older-adult accessibility and usability**: Haesner et al. (2015), Nahm et al. (2004), Cavender et al. (2011), Chiriboga-Casanova et al. (2025)
- **Social media and older adults**: Han et al. (2023), Chou et al. (2013), Norval et al. (2014), Ghenai et al. (2023)
- **Cognitive accessibility**: Castilla et al. (2020), research on mild cognitive impairment and web task performance
- **Standards**: WCAG (Web Content Accessibility Guidelines), Springer LNCS publication standards
- **Methods**: Persona-based walkthrough evaluation, corpus analysis with multimodal enrichment, strategy–practice alignment audits

---

For the full peer-reviewed publication, see the paper citation in [README.md](README.md).
