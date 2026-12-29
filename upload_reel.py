import os
import random
import time
import requests

GRAPH_API_VERSION = "v21.0"
BASE_URL = f"https://graph.facebook.com/{GRAPH_API_VERSION}"

CAR_TOPICS = [
    ("supercar", "Midnight beast mode 🔥🏁 #supercars #blackoutgarage #carreels #viralcars"),
    ("sports car", "Pure exhaust therapy 🏎️💨 #sportscar #jdm #blackoutgarage #carlovers"),
    ("luxury car", "Street kings on 4 wheels 👑🖤 #luxurycars #blackoutgarage #reelsinstagram"),
    ("racing car", "Built different, driven harder 🔥🚀 #racing #cars #blackoutgarage #viral"),
]


def fetch_vertical_car_video(pexels_api_key: str) -> tuple[str, str]:
    """Fetch a random vertical (9:16) car video MP4 URL from Pexels."""
    query, caption = random.choice(CAR_TOPICS)
    resp = requests.get(
        "https://api.pexels.com/videos/search",
        headers={"Authorization": pexels_api_key},
        params={"query": query, "orientation": "portrait", "per_page": 15},
        timeout=20,
    )
    resp.raise_for_status()
    videos = resp.json().get("videos", [])
    if not videos:
        raise RuntimeError(f"No vertical Pexels videos found for query: {query}")

    video = random.choice(videos)
    mp4_files = [
        f for f in video.get("video_files", [])
        if f.get("file_type") == "video/mp4" and f.get("height", 0) > f.get("width", 0)
    ]
    if not mp4_files:
        mp4_files = [f for f in video.get("video_files", []) if f.get("file_type") == "video/mp4"]
    if not mp4_files:
        raise RuntimeError("No MP4 video file found in Pexels response.")

    # Pick HD/best quality under reasonable size
    best = max(mp4_files, key=lambda f: f.get("height", 0))
    return best["link"], caption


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
    pexels_api_key = os.environ.get("PEXELS_API_KEY", "").strip()

    if pexels_api_key:
        video_url, caption = fetch_vertical_car_video(pexels_api_key)
        print(f"Fetched vertical car video: {video_url}")
    else:
        video_url = os.environ["VIDEO_URL"]
        caption = os.environ.get(
            "REEL_CAPTION",
            "Street kings, loud exhausts & pure badmashi on 4 wheels 🔥🏁\n"
            "#cars #supercars #jdm #carreels #blackoutgarage #viralcars",
        )

    result = publish_reel(ig_user_id, access_token, video_url, caption)
    print("Published Reel:", result)
