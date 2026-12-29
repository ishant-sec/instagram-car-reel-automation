import datetime
import os
import random
import time
import requests

GRAPH_API_VERSION = "v21.0"
BASE_URL = f"https://graph.facebook.com/{GRAPH_API_VERSION}"

CAPTIONS = [
    "Street kings, loud exhausts & pure badmashi on 4 wheels 🔥🏁 #cars #blackoutgarage #viralcars #carreels",
    "Midnight beast mode 🖤🚀 #supercars #blackoutgarage #carlovers #reelsinstagram",
    "Built different, driven harder 🏎️💨 #jdm #sportscar #blackoutgarage #viral",
    "Pure exhaust therapy 🔊🔥 #cars #modifiedcars #blackoutgarage #trendingreels",
]


def get_daily_video_from_list(path: str = "videos.txt") -> str | None:
    """Pick a deterministic daily video URL from videos.txt based on day of year."""
    if not os.path.exists(path):
        return None
    with open(path, "r", encoding="utf-8") as f:
        urls = [line.strip() for line in f if line.strip() and not line.strip().startswith("#")]
    if not urls:
        return None
    day_index = datetime.datetime.utcnow().timetuple().tm_yday
    return urls[day_index % len(urls)]


def publish_reel(ig_user_id: str, access_token: str, video_url: str, caption: str) -> dict:
    """Create, poll, and publish an Instagram Reel via the Instagram Graph API."""
    create_resp = requests.post(
        f"{BASE_URL}/{ig_user_id}/media",
        data={
            "media_type": "REELS",
            "video_url": video_url,
            "caption": caption,
            "access_token": access_token,
        },
        timeout=30,
    )
    create_resp.raise_for_status()
    container_id = create_resp.json()["id"]
    print(f"Created container: {container_id}")

    for _ in range(60):
        status_resp = requests.get(
            f"{BASE_URL}/{container_id}",
            params={"fields": "status_code", "access_token": access_token},
            timeout=15,
        )
        status_resp.raise_for_status()
        status = status_resp.json().get("status_code")
        print(f"Container status: {status}")
        if status == "FINISHED":
            break
        if status == "ERROR":
            raise RuntimeError(f"Instagram container processing failed: {status_resp.json()}")
        time.sleep(5)
    else:
        raise TimeoutError("Timed out waiting for Instagram container to finish processing.")

    publish_resp = requests.post(
        f"{BASE_URL}/{ig_user_id}/media_publish",
        data={
            "creation_id": container_id,
            "access_token": access_token,
        },
        timeout=30,
    )
    publish_resp.raise_for_status()
    return publish_resp.json()


if __name__ == "__main__":
    ig_user_id = os.environ["IG_USER_ID"]
    access_token = os.environ["IG_ACCESS_TOKEN"]

    video_url = get_daily_video_from_list("videos.txt") or os.environ["VIDEO_URL"]
    caption = os.environ.get("REEL_CAPTION", random.choice(CAPTIONS))
    print(f"Selected video URL: {video_url}")

    result = publish_reel(ig_user_id, access_token, video_url, caption)
    print("Published Reel:", result)
