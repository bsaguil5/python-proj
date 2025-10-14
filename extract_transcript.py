#!/usr/bin/env python3
"""
YouTube Transcript Extractor

This script extracts transcripts from YouTube videos using the youtube-transcript-api library.
Usage: python extract_transcript.py <youtube_url_or_video_id>
"""

import sys
import re
from youtube_transcript_api import YouTubeTranscriptApi
from youtube_transcript_api._errors import TranscriptsDisabled, NoTranscriptFound


def extract_video_id(url_or_id):
    """
    Extract video ID from various YouTube URL formats or return the ID if already provided.

    Supported formats:
    - https://www.youtube.com/watch?v=VIDEO_ID
    - https://youtu.be/VIDEO_ID
    - VIDEO_ID (direct)
    """
    # Pattern to match YouTube video IDs
    patterns = [
        r'(?:youtube\.com\/watch\?v=|youtu\.be\/|youtube\.com\/embed\/)([a-zA-Z0-9_-]{11})',
        r'^([a-zA-Z0-9_-]{11})$'
    ]

    for pattern in patterns:
        match = re.search(pattern, url_or_id)
        if match:
            return match.group(1)

    return None


def get_transcript(video_id):
    """
    Fetch the transcript for a given YouTube video ID.
    """
    try:
        # Create an instance and fetch the transcript
        api = YouTubeTranscriptApi()
        transcript_data = api.fetch(video_id, ['en'])
        return transcript_data

    except TranscriptsDisabled:
        print("Error: Transcripts are disabled for this video.", file=sys.stderr)
        return None
    except NoTranscriptFound:
        print("Error: No English transcript found for this video.", file=sys.stderr)
        return None
    except Exception as e:
        print(f"Error: {str(e)}", file=sys.stderr)
        return None


def format_transcript(transcript_data, include_timestamps=False):
    """
    Format the transcript data into readable text.
    """
    if include_timestamps:
        formatted_lines = []
        for entry in transcript_data:
            timestamp = entry.start
            minutes = int(timestamp // 60)
            seconds = int(timestamp % 60)
            text = entry.text
            formatted_lines.append(f"[{minutes:02d}:{seconds:02d}] {text}")
        return '\n'.join(formatted_lines)
    else:
        # Just concatenate all text
        return ' '.join([entry.text for entry in transcript_data])


def main():
    if len(sys.argv) < 2:
        print("Usage: python extract_transcript.py <youtube_url_or_video_id> [--timestamps]")
        print("\nExample:")
        print("  python extract_transcript.py https://www.youtube.com/watch?v=dQw4w9WgXcQ")
        print("  python extract_transcript.py dQw4w9WgXcQ --timestamps")
        sys.exit(1)

    url_or_id = sys.argv[1]
    include_timestamps = '--timestamps' in sys.argv

    # Extract video ID
    video_id = extract_video_id(url_or_id)

    if not video_id:
        print("Error: Invalid YouTube URL or video ID.", file=sys.stderr)
        sys.exit(1)

    print(f"Fetching transcript for video ID: {video_id}", file=sys.stderr)

    # Get transcript
    transcript_data = get_transcript(video_id)

    if not transcript_data:
        sys.exit(1)

    # Format and print transcript
    formatted_transcript = format_transcript(transcript_data, include_timestamps)
    print("\n" + "="*80, file=sys.stderr)
    print("TRANSCRIPT:", file=sys.stderr)
    print("="*80 + "\n", file=sys.stderr)
    print(formatted_transcript)

    # Also save to file
    output_file = f"transcript_{video_id}.txt"
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(formatted_transcript)

    print(f"\n\nTranscript saved to: {output_file}", file=sys.stderr)


if __name__ == "__main__":
    main()
