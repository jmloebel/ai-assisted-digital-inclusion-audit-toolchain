#!/usr/bin/env python3
"""
dir_to_json.py - Directory-to-JSON Corpus Compiler

Consolidates multimodal Instagram scrape artifacts (captions, media, OCR text, ASR 
transcriptions) into a single machine-readable JSON corpus for audit analysis. 
Produces a canonical corpus representation that enables corpus-scale tagging, 
sampling, and cross-layer alignment audits.

Expected input structure (output of bb-scrape.py + ocr_images.py + process-videos.sh):
  
  profile_dir/
    YYYY-MM-DD_HH-MM-SS_POST-ID_SHORTCODE/
      caption.txt
      image.jpg / video.mp4 / media_*.jpg / media_*.mp4
      image.txt / video.txt / media_*.txt (OCR/ASR derivatives)

Output JSON structure:
  {
    "profile": "profile_name",
    "posts": [
      {
        "id": "...",
        "caption": "...",
        "shortcode": "...",
        "date": "YYYY-MM-DD",
        "time": "HH:MM:SS",
        "timestamp": "YYYY-MM-DDTHH:MM:SS",
        "media": [
          {"type":"image|video","filename":"...","transcription":"..."},
          ...
        ]
      },
      ...
    ]
  }

Reference:
    Gittens, C.L., Loebel, J.M. (2026). An AI-Assisted Toolchain for Auditing 
    Older-Adult Digital Inclusion Across Government Websites and Instagram: A Barbados 
    Case Study. In: Gao, Q., Zhou, J. (eds) Human Aspects of IT for the Aged 
    Population. HCII 2026. Lecture Notes in Computer Science, vol. 16735. Springer, 
    Cham. https://doi.org/10.1007/978-3-032-30421-6_5
    
    See: https://github.com/jmloebel/ai-assisted-digital-inclusion-audit-toolchain

License: MIT

Author: Curtis L. Gittens, Jens-Martin Loebel
"""

from __future__ import annotations

import argparse
import json
import re
from datetime import datetime
from pathlib import Path
from typing import Optional, List, Dict, Any, Tuple


POST_DIR_RE = re.compile(
    r"^(?P<date>\d{4}-\d{2}-\d{2})_"
    r"(?P<time>\d{2}-\d{2}-\d{2})_"
    r"(?P<id>\d+)_(?P<shortcode>[A-Za-z0-9_-]+)$"
)

MEDIA_INDEX_RE = re.compile(r"^media_(\d+)$", re.IGNORECASE)


def read_text_file(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8", errors="replace").strip()
    except FileNotFoundError:
        return ""
    except Exception:
        # If something odd happens (permissions, etc.), keep going.
        return ""


def media_type_from_suffix(suffix: str) -> Optional[str]:
    s = suffix.lower()
    if s in {".jpg", ".jpeg", ".png", ".bmp", ".tiff", ".tif"}:
        return "image"
    if s == ".mp4":
        return "video"
    return None


def find_media_files(post_dir: Path) -> List[Path]:
    """
    Returns media files in the post directory.
    Priority:
      1) image.jpg / video.mp4 (single-media)
      2) media_0.*, media_1.*, ... (carousel)
    """
    single_image = post_dir / "image.jpg"
    single_video = post_dir / "video.mp4"

    if single_image.exists() and single_image.is_file():
        return [single_image]
    if single_video.exists() and single_video.is_file():
        return [single_video]

    # Carousel: media_0.jpg/mp4 etc.
    candidates: List[Tuple[int, Path]] = []
    for p in post_dir.iterdir():
        if not p.is_file():
            continue
        if media_type_from_suffix(p.suffix) is None:
            continue
        m = MEDIA_INDEX_RE.match(p.stem)
        if not m:
            continue
        idx = int(m.group(1))
        candidates.append((idx, p))

    candidates.sort(key=lambda t: t[0])
    return [p for _, p in candidates]


def parse_post_dir_name(name: str) -> Optional[Dict[str, str]]:
    m = POST_DIR_RE.match(name)
    if not m:
        return None
    return m.groupdict()


def build_post_object(post_dir: Path) -> Optional[Dict[str, Any]]:
    parsed = parse_post_dir_name(post_dir.name)
    if not parsed:
        return None

    date_str = parsed["date"]  # YYYY-MM-DD
    time_hyphen = parsed["time"]  # HH-MM-SS
    time_str = time_hyphen.replace("-", ":")  # HH:MM:SS

    # Timestamp as ISO-like string without timezone: YYYY-MM-DDTHH:MM:SS
    timestamp_str = f"{date_str}T{time_str}"

    caption = read_text_file(post_dir / "caption.txt")
    post_id = parsed["id"]          # keep as string
    shortcode = parsed["shortcode"]

    media_paths = find_media_files(post_dir)
    media_list: List[Dict[str, str]] = []

    for mp in media_paths:
        mtype = media_type_from_suffix(mp.suffix)
        if not mtype:
            continue

        transcription_path = mp.with_suffix(".txt")
        transcription = read_text_file(transcription_path)

        media_list.append(
            {
                "type": mtype,
                "filename": mp.name,
                "transcription": transcription if transcription is not None else "",
            }
        )

    return {
        "id": str(post_id),
        "caption": caption,
        "shortcode": shortcode,
        "date": date_str,
        "time": time_str,
        "timestamp": timestamp_str,
        "media": media_list,
    }


def main() -> int:
    ap = argparse.ArgumentParser(
        description="Convert scraped Instagram profile directory to one JSON file."
    )
    ap.add_argument(
        "profile_dir",
        type=str,
        help="Path to the profile directory (top folder named as the profile).",
    )
    ap.add_argument(
        "-o",
        "--output",
        type=str,
        default=None,
        help="Output JSON file path (default: <profile_dir>/<profile>.json).",
    )
    ap.add_argument(
        "--sort",
        choices=["asc", "desc", "none"],
        default="asc",
        help="Sort posts by parsed timestamp (default: asc).",
    )
    args = ap.parse_args()

    profile_dir = Path(args.profile_dir).expanduser().resolve()
    if not profile_dir.exists() or not profile_dir.is_dir():
        raise SystemExit(f"Not a directory: {profile_dir}")

    profile_name = profile_dir.name
    output_path = (
        Path(args.output).expanduser().resolve()
        if args.output
        else (profile_dir / f"{profile_name}.json")
    )

    posts: List[Dict[str, Any]] = []
    for child in profile_dir.iterdir():
        if not child.is_dir():
            continue
        post_obj = build_post_object(child)
        if post_obj is None:
            continue
        posts.append(post_obj)

    if args.sort != "none":
        def sort_key(p: Dict[str, Any]) -> datetime:
            # timestamp like YYYY-MM-DDTHH:MM:SS
            try:
                return datetime.strptime(p["timestamp"], "%Y-%m-%dT%H:%M:%S")
            except Exception:
                return datetime.min

        posts.sort(key=sort_key, reverse=(args.sort == "desc"))

    out = {"profile": profile_name, "posts": posts}

    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=2)

    print(f"Wrote {len(posts)} posts to: {output_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
