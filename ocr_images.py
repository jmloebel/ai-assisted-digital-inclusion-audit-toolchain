#!/usr/bin/env python3
"""
ocr_images.py - Optical Character Recognition for Social Media Analysis

This module extracts embedded text from images using OCR to support multimodal 
digital inclusion audits. OCR derivatives are stored as sidecar `.txt` files linked 
to source media, enabling text extraction from poster-style images without requiring 
manual transcription.

Supported OCR backend:
  - ocrmac (macOS, uses Apple Vision framework)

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

import argparse
from pathlib import Path

# Supported image extensions
DEFAULT_IMAGE_EXTENSIONS = (".jpg", ".jpeg", ".png", ".bmp", ".tiff")


def parse_arguments() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description='Extract text from images using OCR.',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog='''
Examples:
  python3 ocr_images.py --input-dir ./images
  python3 ocr_images.py --input-dir ./images --output-dir ./ocr-output
  python3 ocr_images.py --input-dir ./images --skip-existing
        '''
    )
    parser.add_argument(
        '--input-dir',
        type=str,
        required=True,
        help='Directory containing images (required)'
    )
    parser.add_argument(
        '--output-dir',
        type=str,
        default=None,
        help=(
            'Directory for OCR outputs. By default, .txt sidecars are written '
            'next to each image so dir_to_json.py can find them.'
        )
    )
    parser.add_argument(
        '--skip-existing',
        action='store_true',
        default=False,
        help='Skip images that already have .txt files'
    )
    parser.add_argument(
        '--extensions',
        type=str,
        default=','.join(DEFAULT_IMAGE_EXTENSIONS),
        help=(
            'Comma-separated image extensions to process '
            '(default: .jpg,.jpeg,.png,.bmp,.tiff)'
        )
    )
    return parser.parse_args()


def load_ocr_backend():
    try:
        from ocrmac import ocrmac
    except ImportError as exc:
        raise SystemExit(
            "Error: ocrmac is required for OCR on macOS. Install it with "
            "`python3 -m pip install 'ocrmac>=0.3.0'`."
        ) from exc
    return ocrmac


def output_text_path(image_path: Path, input_dir: Path, output_dir: Path | None) -> Path:
    if output_dir is None:
        return image_path.with_suffix(".txt")

    relative_path = image_path.relative_to(input_dir)
    return (output_dir / relative_path).with_suffix(".txt")


def main():
    args = parse_arguments()
    ocrmac = load_ocr_backend()
    
    input_dir = Path(args.input_dir).expanduser().resolve()
    if not input_dir.is_dir():
        print(f"Error: Input directory does not exist: {input_dir}")
        return 1
    
    output_dir = Path(args.output_dir).expanduser().resolve() if args.output_dir else None
    if output_dir is not None:
        output_dir.mkdir(parents=True, exist_ok=True)
    
    # Parse extensions
    extensions = {ext.strip().lower() for ext in args.extensions.split(',') if ext.strip()}
    
    print(f"Scanning for images in: {input_dir}")
    print(f"Output directory: {output_dir if output_dir else 'next to each image'}")
    print(f"Processing extensions: {', '.join(sorted(extensions))}")
    
    files_processed = 0
    
    for image_path in input_dir.rglob("*"):
        if not image_path.is_file() or image_path.suffix.lower() not in extensions:
            continue

        text_path = output_text_path(image_path, input_dir, output_dir)

        if args.skip_existing and text_path.exists():
            print(f"Skipping (already exists): {text_path}")
            continue

        print(f"Processing: {image_path}...")

        try:
            annotations = ocrmac.OCR(str(image_path)).recognize()
            extracted_text = [text for text, confidence, bbox in annotations]
            full_text = "\n".join(extracted_text)

            if full_text.strip():
                text_path.parent.mkdir(parents=True, exist_ok=True)
                text_path.write_text(full_text, encoding="utf-8")
                print(f"Saved: {text_path}")
                files_processed += 1
            else:
                print(f"No text found in: {image_path}")

        except Exception as e:
            print(f"Error processing {image_path}: {e}")

    print(f"Done! Processed {files_processed} images.")
    return 0

if __name__ == "__main__":
    exit(main())
