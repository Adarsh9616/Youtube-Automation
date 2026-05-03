# YouTube Automation

A Python project for automating YouTube content creation and posting with AI-assisted scripts, metadata generation, and upload scheduling.

## What it does

- Generates video ideas, titles, descriptions, and tags
- Produces an upload plan and release schedule
- Uploads videos to YouTube with metadata via the YouTube Data API
- Stores configuration in `.env`
- Includes a simple CLI for content generation and posting

## Quick start

1. Create and activate a Python virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Copy `.env.example` to `.env` and set your API keys:

```bash
cp .env.example .env
```

4. Run the CLI:

```bash
python -m youtube_automation.main generate
python -m youtube_automation.main upload --video-file "./assets/video.mp4"
```

## Project structure

- `src/youtube_automation/` — application package
- `tests/` — unit tests
- `.env.example` — sample environment variables
- `README.md` — project overview

## Notes

This starter project is designed to be extended with custom video generation, thumbnail creation, and production workflows.
# Youtube-Automation
