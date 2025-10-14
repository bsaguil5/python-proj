# Python Utilities: YouTube Transcript and Policy Iteration (Alamo)

This repository contains two Python scripts:

- `extract_transcript.py`: Fetch and save YouTube video transcripts using `youtube-transcript-api`.
- `policy_iteration_alamo.py`: A small playground for dynamic programming and search (policy evaluation/iteration and forward search) on a toy MDP.

The repo is configured to ignore any transcript text files (including the provided sample `transcript_COOAssGkF6I.txt`).

## Requirements

- Python 3.8+
- Windows PowerShell (commands below assume Windows)

Install dependencies into your preferred environment:

```powershell
python -m pip install -r requirements.txt
```

## Usage

### 1) Extract a YouTube transcript

`extract_transcript.py` accepts either a full YouTube URL or a video ID. It prints the transcript to stdout and also saves it to `transcript_<VIDEO_ID>.txt`. Optionally include `--timestamps` to prefix each line with `[mm:ss]`.

Examples:

```powershell
# Using a full URL
python extract_transcript.py https://www.youtube.com/watch?v=dQw4w9WgXcQ

# Using a video ID
python extract_transcript.py dQw4w9WgXcQ

# Include timestamps
python extract_transcript.py dQw4w9WgXcQ --timestamps
```

Notes:
- Only videos with transcripts enabled and an English transcript available will succeed.
- On success, a file like `transcript_dQw4w9WgXcQ.txt` is written. All `transcript_*.txt` files are git-ignored by default.

### 2) Run the policy iteration/forward search toy example

`policy_iteration_alamo.py` defines a small MDP, a few helper routines (lookahead, greedy, policy evaluation), and invokes a simple forward search from a start state with depth 4.

Run it with:

```powershell
python policy_iteration_alamo.py
```

You should see the chosen action and value printed for the forward search configuration in the script. Feel free to modify the state/action space and transitions to experiment.

## Git setup and pushing

This project is ready to be initialized as a Git repository. The `.gitignore` already excludes the provided transcript and any generated transcript files.

Initialize and commit locally:

```powershell
git init
git checkout -b main
git add .
git commit -m "Initial commit: transcript extractor and MDP toy example"
```

Add a remote and push (replace the URL with your own repository):

```powershell
git remote add origin https://github.com/<your-username>/<your-repo>.git
# If the repo is empty/new, the first push creates main
git push -u origin main
```

If using SSH instead of HTTPS:

```powershell
git remote add origin git@github.com:<your-username>/<your-repo>.git
git push -u origin main
```

## Notes

- The transcript sample `transcript_COOAssGkF6I.txt` and all generated `transcript_*.txt` files are ignored by Git.
- If you run into issues with `youtube-transcript-api` (e.g., region restrictions or no English transcript), try another video ID.
