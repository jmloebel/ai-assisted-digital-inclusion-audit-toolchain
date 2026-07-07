#!/bin/zsh

# process-videos.sh - Video-to-Text Transcription Pipeline
#
# Converts video files to text via automatic speech recognition (ASR) to support 
# multimodal digital inclusion audits. Transcription derivatives are stored as sidecar 
# `.txt` files linked to source video, enabling analysis of procedural information 
# embedded in spoken video without manual transcription.
#
# Dependencies:
#   - ffmpeg: Audio extraction from video
#   - whisper.cpp: Offline ASR model and CLI
#
# Reference:
#   Gittens, C.L., Loebel, J.M. (2026). An AI-Assisted Toolchain for Auditing 
#   Older-Adult Digital Inclusion Across Government Websites and Instagram: A Barbados 
#   Case Study. In: Gao, Q., Zhou, J. (eds) Human Aspects of IT for the Aged 
#   Population. HCII 2026. Lecture Notes in Computer Science, vol. 16735. Springer, 
#   Cham. https://doi.org/10.1007/978-3-032-30421-6_5
#   
#   See: https://github.com/jmloebel/ai-assisted-digital-inclusion-audit-toolchain
#
# License: MIT
#
# Authors: Curtis L. Gittens, Jens-Martin Loebel
#

# Script to transcribe video files to text using ffmpeg and whisper.cpp
# Usage: ./process-videos.sh --input-dir <dir> --whisper-model <model> --whisper-cli <cli-path> [--output-dir <dir>] [--ffmpeg-path ffmpeg]

# Parse command-line arguments
INPUT_DIR=""
OUTPUT_DIR=""
WHISPER_MODEL=""
WHISPER_CLI=""
FFMPEG_PATH="ffmpeg"

while [[ $# -gt 0 ]]; do
    case $1 in
        --input-dir)
            INPUT_DIR="$2"
            shift 2
            ;;
        --output-dir)
            OUTPUT_DIR="$2"
            shift 2
            ;;
        --whisper-model)
            WHISPER_MODEL="$2"
            shift 2
            ;;
        --whisper-cli)
            WHISPER_CLI="$2"
            shift 2
            ;;
        --ffmpeg-path)
            FFMPEG_PATH="$2"
            shift 2
            ;;
        --help)
            echo "Usage: $0 --input-dir <directory> --whisper-model <model-path> --whisper-cli <cli-path> [OPTIONS]"
            echo ""
            echo "Required arguments:"
            echo "  --input-dir         Directory containing .mp4 files to transcribe"
            echo "  --whisper-model     Path to whisper model file (.bin)"
            echo "  --whisper-cli       Path to whisper-cli executable"
            echo ""
            echo "Optional arguments:"
            echo "  --output-dir        Output directory for transcriptions (default: sidecar next to each video)"
            echo "  --ffmpeg-path       Path to ffmpeg executable (default: ffmpeg)"
            echo "  --help              Show this help message"
            echo ""
            echo "Examples:"
            echo "  $0 --input-dir ./videos --whisper-model ./models/model.bin --whisper-cli ./whisper-cli"
            echo "  $0 --input-dir ./videos --whisper-model ./models/model.bin --whisper-cli ./whisper-cli --output-dir ./transcriptions"
            exit 0
            ;;
        *)
            echo "Unknown option: $1"
            exit 1
            ;;
    esac
done

# Validate required arguments
if [[ -z "$INPUT_DIR" ]]; then
    echo "Error: --input-dir is required"
    exit 1
fi

if [[ -z "$WHISPER_MODEL" ]]; then
    echo "Error: --whisper-model is required"
    exit 1
fi

if [[ -z "$WHISPER_CLI" ]]; then
    echo "Error: --whisper-cli is required"
    exit 1
fi

# Validate paths exist
if [[ ! -d "$INPUT_DIR" ]]; then
    echo "Error: Input directory does not exist: $INPUT_DIR"
    exit 1
fi

if [[ ! -f "$WHISPER_MODEL" ]]; then
    echo "Error: Whisper model file does not exist: $WHISPER_MODEL"
    exit 1
fi

if [[ ! -f "$WHISPER_CLI" ]]; then
    echo "Error: Whisper CLI executable does not exist: $WHISPER_CLI"
    exit 1
fi

# Create output directory if it doesn't exist
INPUT_DIR="${INPUT_DIR:A}"
if [[ -n "$OUTPUT_DIR" ]]; then
    OUTPUT_DIR="${OUTPUT_DIR:A}"
    mkdir -p "$OUTPUT_DIR"
fi

echo "[*] Starting video transcription"
echo "    Input directory: $INPUT_DIR"
if [[ -n "$OUTPUT_DIR" ]]; then
    echo "    Output directory: $OUTPUT_DIR"
else
    echo "    Output directory: sidecar next to each video"
fi
echo "    Whisper model: $WHISPER_MODEL"
echo "    Whisper CLI: $WHISPER_CLI"
echo ""

# **/*.mp4 looks for mp4 files in all subfolders recursively
# (.N) prevents errors if no files are found
processed_count=0
for video_file in "$INPUT_DIR"/**/*.mp4(.N); do
    
    # Get the file name without the extension (e.g., video.mp4 -> video)
    # and add .txt to the end
    filename=$(basename "$video_file")
    output_stem="${filename%.*}"

    if [[ -n "$OUTPUT_DIR" ]]; then
        relative_path="${video_file#$INPUT_DIR/}"
        relative_dir=$(dirname "$relative_path")
        if [[ "$relative_dir" == "." ]]; then
            target_dir="$OUTPUT_DIR"
        else
            target_dir="$OUTPUT_DIR/$relative_dir"
        fi
    else
        target_dir=$(dirname "$video_file")
    fi

    mkdir -p "$target_dir"
    output_file_txt="$output_stem.txt"
    output_file_path="$target_dir/$output_file_txt"

    # check if output file already exists
    if [ -f "$output_file_path" ]; then
        echo "   [-] Output file already exists, skipping: $output_file_txt"
        continue
    fi

    echo "[+] Processing: $filename"
    temp_file=$(mktemp "/tmp/process-videos.XXXXXX")

    # Convert video to WAV for Whisper
    if ! "$FFMPEG_PATH" -i "$video_file" -ar 16000 -ac 1 -c:a pcm_s16le -f wav "$temp_file" 2>/dev/null; then
        echo "   [!] Error converting video to WAV: $filename"
        rm -f "$temp_file"
        continue
    fi
    
    # Run whisper transcription
    if ! "$WHISPER_CLI" -m "$WHISPER_MODEL" -f "$temp_file" -of "$output_stem" -otxt --output-dir "$target_dir" 2>/dev/null; then
        echo "   [!] Error transcribing audio: $filename"
        rm -f "$temp_file"
        continue
    fi
    
    rm -f "$temp_file"
    echo "   [+] Transcription saved: $output_file_txt"
    processed_count=$((processed_count + 1))

done

echo ""
echo "[*] Done! Processed $processed_count videos."
