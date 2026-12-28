# Daily Viral Car Reel Uploader (Instagram Automation)

An Antigravity scheduled automation that runs daily at **12:00 PM (Asia/Kolkata)** to prepare a viral car-related vertical video (`9:16` MP4) and publish it as an Instagram Reel via the **Instagram Graph API**.

## Setup

1. **Instagram Graph API Credentials**:
   - `IG_USER_ID`: Your Instagram Business or Creator account ID.
   - `IG_ACCESS_TOKEN`: A valid Meta Graph API access token with `instagram_content_publish` permissions.
2. **Video Source**:
   - Provide a public `video_url` (required by the Instagram Graph API) or configure a local queue/hosting setup for your `9:16` MP4 clips.
3. **Schedule**:
   - Configured in `sidecar.json` with `CRON_TZ=Asia/Kolkata 0 12 * * *`.
