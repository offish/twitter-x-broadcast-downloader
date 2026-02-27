from os import getenv
from pathlib import Path
from typing import Any, Dict, Optional, Union

import requests
import yt_dlp
from dotenv import load_dotenv

load_dotenv()
API_URL = "https://api.x.com/1.1"


def get_broadcast_data(broadcast_url: str) -> Union[Dict[str, Any], str]:
    broadcast_id = broadcast_url.rstrip("/").split("/")[-1]
    params = {"ids": broadcast_id, "include_events": "true"}
    url = API_URL + "/broadcasts/show.json"
    r = requests.get(url, params=params)

    if r.status_code != 200:
        return r.text

    return r.json()


def get_media_key(broadcast_data: Dict[str, Any]) -> Optional[str]:
    broadcasts = broadcast_data.get("broadcasts", {})
    keys = list(broadcasts.keys())

    if not keys:
        return

    key = keys[0]
    return broadcasts[key].get("media_key")


def get_playback_url(media_key: str) -> Optional[str]:
    r = requests.get(f"{API_URL}/live_video_stream/status/{media_key}")

    if r.status_code != 200:
        return None

    response = r.json()
    source = response.get("source", {})
    return source.get("noRedirectPlaybackUrl")


def download_broadcast(media_key: str, playback_url: str) -> None:
    file_name = f"{media_key}.mp4"
    path = Path(__file__).parent.parent / "downloads" / file_name
    print(f"Downloading the broadcast as {file_name}...")

    ydl_opts = {
        "outtmpl": path.as_posix(),
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([playback_url])


def try_download_broadcast(broadcast_url: str) -> None:
    url = broadcast_url.strip()
    broadcast_data = get_broadcast_data(url)

    if isinstance(broadcast_data, str):
        print(f"Error getting broadcast data: {broadcast_data}")
        return

    media_key = get_media_key(broadcast_data)

    if not media_key:
        print("Error getting media key")
        return

    print(f"Got media key {media_key}")
    playback_url = get_playback_url(media_key)

    if not playback_url:
        print("Error getting playback URL")
        return

    print(f"Got playback URL {playback_url}")
    download = int(getenv("DOWNLOAD") or 1)

    if download:
        download_broadcast(media_key, playback_url)
    else:
        print("Download disabled.")
