#!/usr/bin/env python3
"""
bb-scrape.py - Instagram Scraper for Digital Inclusion Audits

This module collects Instagram posts from public government accounts for multimodal 
analysis and digital inclusion auditing. Posts (captions, media metadata, and media 
files) are persisted as inspectable artifacts to support traceability from derived 
indicators back to original evidence.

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

import os
import json
import time
import argparse
from datetime import datetime
from typing import Tuple

try:
    import requests
except ImportError:  # Keep --help usable before dependencies are installed.
    requests = None


def parse_arguments() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description='Scrape Instagram profile posts, media, and captions.',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog='''
Examples:
  python3 bb-scrape.py --username exampleprofile
  python3 bb-scrape.py --username exampleprofile --output-dir ./my_downloads --start-date 2024-01-01 --end-date 2024-12-31
  python3 bb-scrape.py --username exampleprofile --instagram-app-id <YOUR_APP_ID> --instagram-doc-id <YOUR_DOC_ID>

Environment Variables:
  INSTAGRAM_APP_ID       Override default Instagram App ID
  INSTAGRAM_DOCUMENT_ID  Override default Instagram Document ID
        '''
    )
    parser.add_argument(
        '--username',
        type=str,
        required=True,
        help='Instagram username to scrape (required)'
    )
    parser.add_argument(
        '--output-dir',
        type=str,
        default='instagram_downloads',
        help='Directory to save downloads (default: instagram_downloads)'
    )
    parser.add_argument(
        '--start-date',
        type=str,
        default='2025-01-01',
        help='Start date filter (YYYY-MM-DD, default: 2025-01-01)'
    )
    parser.add_argument(
        '--end-date',
        type=str,
        default='2025-12-31',
        help='End date filter (YYYY-MM-DD, default: 2025-12-31)'
    )
    parser.add_argument(
        '--timeout',
        type=int,
        default=10,
        help='Request timeout in seconds (default: 10)'
    )
    parser.add_argument(
        '--instagram-app-id',
        type=str,
        default=None,
        help='Instagram App ID (can also use env var INSTAGRAM_APP_ID)'
    )
    parser.add_argument(
        '--instagram-doc-id',
        type=str,
        default=None,
        help='Instagram Document ID (can also use env var INSTAGRAM_DOCUMENT_ID)'
    )
    parser.add_argument(
        '--user-agent',
        type=str,
        default='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
        help='User-Agent header for requests (default: Windows Chrome)'
    )
    return parser.parse_args()

# Instagram API Constants
# Note: These IDs may change when Instagram updates their API.
# Users can override these via CLI arguments or environment variables.
# To find your own IDs:
#   1. Open instagram.com in a browser
#   2. Open Developer Tools (F12)
#   3. Go to Network tab
#   4. Search for "graphql" requests
#   5. Look for the app_id and doc_id in request headers/body
#
# Default values (may become outdated):
DEFAULT_INSTAGRAM_APP_ID = 'ADD_ID_HERE'
DEFAULT_INSTAGRAM_DOCUMENT_ID = "ADD_ID_HERE"


def ensure_dir(path):
    if not os.path.exists(path):
        os.makedirs(path)


def require_requests():
    if requests is None:
        raise SystemExit(
            "Error: the 'requests' package is required. Install dependencies with "
            "`python3 -m pip install -r requirements.txt`."
        )


def download_file(url, folder, filename, timeout, headers=None):
    """Downloads a file from a URL to the specified folder."""
    require_requests()
    if not url:
        print(f"   [!] Missing URL for {filename}; skipping.")
        return

    file_path = os.path.join(folder, filename)
    # check if file already exists
    if os.path.exists(file_path):
        print(f"   [-] File already exists: {filename}")
        return
    
    try:
        response = requests.get(url, stream=True, timeout=timeout, headers=headers)
        if response.status_code == 200:
            file_path = os.path.join(folder, filename)
            with open(file_path, 'wb') as f:
                for chunk in response.iter_content(1024):
                    f.write(chunk)
            print(f"   [+] Saved: {filename}")
        else:
            print(f"   [!] Failed to download {url}: Status {response.status_code}")
    except Exception as e:
        print(f"   [!] Error downloading {filename}: {e}")


def parse_post(
    node,
    base_folder,
    start_date: float,
    end_date: float,
    timeout: int,
    headers: dict,
) -> Tuple[bool, float]:
    """Extracts media and caption from a post node and saves them."""
    if "shortcode" in node:
        shortcode = node.get('shortcode')
        post_id = node.get('id')
    else:
        shortcode = node.get('code')
        post_id = node.get('pk')

    if "taken_at_timestamp" in node:
        timestamp = node.get('taken_at_timestamp')
    else:
        timestamp = node.get('taken_at')
    if timestamp is None:
        print("   [-] Skipping post without timestamp.")
        return False, end_date

    is_video = node.get('is_video')
    if node.get('video_versions'): is_video = True
    
    # Check if post is within date range
    if not (start_date <= timestamp <= end_date):
        print(f"   [-] Skipping post {shortcode}: Outside date range.")
        return False, timestamp

    post_date_str = datetime.fromtimestamp(timestamp).strftime('%Y-%m-%d_%H-%M-%S')
    post_folder = os.path.join(base_folder, f"{post_date_str}_{post_id}_{shortcode}")
    ensure_dir(post_folder)

    # 1. Save Caption
    edges = node.get('edge_media_to_caption', {}).get('edges', [])
    caption = edges[0]['node']['text'] if edges else ""
    if not edges and node.get('caption'):
        caption = node['caption']['text']
    with open(os.path.join(post_folder, 'caption.txt'), 'w', encoding='utf-8') as f:
        f.write(caption)

    # 2. Save Media
    # Check for Carousel (Sidecar)
    if 'edge_sidecar_to_children' in node:
        children = node['edge_sidecar_to_children']['edges']
        for index, child in enumerate(children):
            child_node = child['node']
            img_url = child_node.get('display_url')
            vid_url = child_node.get('video_url')
            
            # Prefer video if available
            target_url = vid_url if child_node.get('is_video') else img_url
            ext = 'mp4' if child_node.get('is_video') else 'jpg'
            download_file(target_url, post_folder, f"media_{index}.{ext}", timeout, headers)
    elif 'carousel_media' in node and isinstance(node['carousel_media'], list):
        children = node['carousel_media']
        for index, child_node in enumerate(children):
            child_is_video = child_node.get('is_video')
            if child_node.get('video_versions'): child_is_video = True

            img_url = child_node.get('display_url') if child_node.get('display_url') else child_node.get('display_uri')
            vid_url = child_node.get('video_url')
            if (child_node.get('video_versions') and 
                isinstance(child_node.get('video_versions'), list) and 
                len(child_node.get('video_versions')) > 0):
                vid_url = child_node['video_versions'][0].get('url')
            
            # Prefer video if available
            target_url = vid_url if child_is_video else img_url
            ext = 'mp4' if child_is_video else 'jpg'
            download_file(target_url, post_folder, f"media_{index}.{ext}", timeout, headers)

    # Single Video
    elif is_video:
        video_url = node.get('video_url')
        if (node.get('video_versions') and 
            isinstance(node.get('video_versions'), list) and 
            len(node.get('video_versions')) > 0):
            video_url = node['video_versions'][0].get('url')

        # Sometimes video_url is not in the timeline object, only in detail view.
        # If missing, we fallback to display_url (thumbnail) or might need a detail request.
        if video_url:
            download_file(video_url, post_folder, "video.mp4", timeout, headers)
        else:
            print(f"   [!] Video URL missing for {shortcode} (might need detail scrape). Downloading thumbnail.")
            download_file(node.get('display_url'), post_folder, "thumbnail.jpg", timeout, headers)

    # Single Image
    else:
        img_url = node.get('display_url') if node.get('display_url') else node.get('display_uri')
        download_file(img_url, post_folder, "image.jpg", timeout, headers)

    return True, timestamp


def scrape_instagram(username: str, output_dir: str, start_date_str: str, end_date_str: str, 
                      timeout: int, instagram_app_id: str, instagram_doc_id: str, user_agent: str):
    """Scrape Instagram profile."""
    require_requests()
    try:
        start_date = datetime.strptime(start_date_str, '%Y-%m-%d').timestamp()
        end_date = datetime.strptime(end_date_str, '%Y-%m-%d').replace(hour=23, minute=59, second=59).timestamp()
    except ValueError as e:
        print(f"[!] Invalid date format: {e}")
        return
    
    print(f"[*] Starting scrape for user: {username}")
    print(f"[*] Date range: {start_date_str} to {end_date_str}")
    base_folder = os.path.join(output_dir, username)
    ensure_dir(base_folder)

    # Step 1: Initial Profile Scrape (using the hidden API endpoint)
    # This endpoint returns JSON directly, which is cleaner than parsing HTML.
    print("[*] Fetching profile data...")
    initial_url = f"https://www.instagram.com/api/v1/users/web_profile_info/?username={username}"
    
    try:

        headers = {
            "x-ig-app-id": instagram_app_id,
            "X-Requested-With": "XMLHttpRequest",
            "User-Agent": user_agent
        }

        response = requests.get(initial_url, headers=headers, timeout=timeout)
        response.raise_for_status()
        data = response.json()
        
    except Exception as e:
        print(f"[!] Failed to fetch profile: {e}")
        return

    user_data = data['data']['user']
    user_id = user_data['id']
    timeline = user_data['edge_owner_to_timeline_media']
    
    has_next_page = timeline['page_info']['has_next_page']
    end_cursor = timeline['page_info']['end_cursor']
    posts = timeline['edges']

    print(f"[*] User ID: {user_id}")
    print(f"[*] Found {len(posts)} initial posts. Processing...")
    last_id = 0
    # Process first batch
    for post in posts:
        _kept, ts = parse_post(post['node'], base_folder, start_date, end_date, timeout, headers)
        last_id = post['node']['id']
        if ts < start_date:
            print("[*] Reached posts older than date range. Stopping.")
            return

    # Step 2: Pagination Loop (GraphQL)
    end_cursor = f"{last_id}_{user_id}"

    while has_next_page:
        print(f"[*] Fetching next page (Cursor: {end_cursor}...)...")
        
        # Construct GraphQL variables
        query_vars = json.dumps({
            "data": {
                "count": 12,
                "include_reel_media_seen_timestamp": True,
                "include_relationship_info": True,
                "latest_besties_reel_media": True,
                "latest_reel_media": True
            },
            "first": 12, # Fetch 12 at a time
            "last": None,
            "after": f"{end_cursor}",
            "username": f"{username}",
            "__relay_internal__pv__PolarisIsLoggedInrelayprovider": True,
            "__relay_internal__pv__PolarisShareSheetV3relayprovider": True
        }, separators=(',', ':'))
        
        graphql_url = f"https://instagram.com/graphql/query/?doc_id={instagram_doc_id}&variables={query_vars}"

        try:
            headers = {
                "x-ig-app-id": instagram_app_id,
                "X-Requested-With": "XMLHttpRequest",
                "User-Agent": user_agent,
            }
            response = requests.get(graphql_url, headers=headers, timeout=timeout)
            response.raise_for_status()
            data = response.json()

            # --- DEBUGGING CHECK ---
            if 'data' not in data:
                print("\n[!] ERROR: Instagram returned unexpected JSON.")
                print(f"[!] Response: {data}")
                print("[!] The Instagram API IDs might be outdated. Try updating them using --instagram-app-id and --instagram-doc-id")
                break

        except Exception as e:
            print(f"[!] Error fetching next page: {e}")
            break

        timeline = data['data']['xdt_api__v1__feed__user_timeline_graphql_connection']
        has_next_page = timeline['page_info']['has_next_page']
        end_cursor = timeline['page_info']['end_cursor']
        posts = timeline['edges']

        print(f"   > Processing {len(posts)} posts...")
        for post in posts:
            _kept, ts = parse_post(post['node'], base_folder, start_date, end_date, timeout, headers)
            
            # If we hit a post older than start date, we are done
            if ts < start_date:
                print("[*] Reached posts older than date range. Scraping finished.")
                return
            
            # If post is in future (rare case), skip it
            if ts > end_date:
                continue

    print("[*] No more pages available.")


if __name__ == "__main__":
    args = parse_arguments()
    
    # Get Instagram API IDs from CLI args, environment variables, or defaults
    instagram_app_id = args.instagram_app_id or os.environ.get('INSTAGRAM_APP_ID', DEFAULT_INSTAGRAM_APP_ID)
    instagram_doc_id = args.instagram_doc_id or os.environ.get('INSTAGRAM_DOCUMENT_ID', DEFAULT_INSTAGRAM_DOCUMENT_ID)
    
    print("[*] Using Instagram API IDs:")
    print(f"    App ID: {instagram_app_id}")
    print(f"    Document ID: {instagram_doc_id}")
    print()
    
    scrape_instagram(
        username=args.username,
        output_dir=args.output_dir,
        start_date_str=args.start_date,
        end_date_str=args.end_date,
        timeout=args.timeout,
        instagram_app_id=instagram_app_id,
        instagram_doc_id=instagram_doc_id,
        user_agent=args.user_agent
    )
