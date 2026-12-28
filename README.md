# Blackout Garage — Daily Viral Car Reel Automation

Automated Instagram Reel publisher for **`@black_outgarage`** powered by **GitHub Actions** and the **Instagram Graph API**.

## How It Works

1. **Daily Schedule:** `.github/workflows/daily_reel.yml` runs automatically every day at **12:00 PM IST (`30 6 * * *` UTC)**, and also supports manual runs via **Actions → Run workflow**.
2. **Publishing Script:** `upload_reel.py` creates a Reel media container on Instagram, polls until processing is `FINISHED`, and publishes it to `@black_outgarage`.

## GitHub Secrets Setup

Add the following under **Settings → Secrets and variables → Actions**:

- `IG_USER_ID`: Instagram Business/Creator Account ID
- `IG_ACCESS_TOKEN`: Meta Graph API Access Token (`instagram_basic`, `instagram_content_publish`)
- `VIDEO_URL`: Direct public URL to a vertical (`9:16`) `.mp4` car video
- `PEXELS_API_KEY` *(optional)*: If provided, automatically fetches a random vertical car video from Pexels

## Files

- `upload_reel.py` — Instagram Graph API Reel uploader
- `.github/workflows/daily_reel.yml` — GitHub Actions daily cron workflow
- `requirements.txt` — Python dependencies (`requests`)
- `sidecar.json` — Local Antigravity scheduled automation config
- `SECURITY.md` — Security & credential handling policy
