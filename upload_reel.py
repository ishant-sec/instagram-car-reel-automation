import os
import time
import requests

GRAPH_API_VERSION = "v21.0"
BASE_URL = f"https://graph.facebook.com/{GRAPH_API_VERSION}"


def publish_reel(ig_user_id: str, access_token: str, video_url: str, caption: str) -> dict:
    """Create, poll, and publish an Instagram Reel via the Instagram Graph API."""
    # 1. Create media container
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

    # 2. Poll until container is FINISHED
    for _ in range(30):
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

    # 3. Publish the Reel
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
    video_url = os.environ["VIDEO_URL"]
    caption = os.environ.get(
        "REEL_CAPTION",
        "Street kings, loud exhausts & pure badmashi on 4 wheels 🔥🏁\n"
        "#cars #supercars #jdm #carreels #blackoutgarage #viralcars",
    )
    result = publish_reel(ig_user_id, access_token, video_url, caption)
    print("Published Reel:", result)
