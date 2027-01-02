import os
import re
from dataclasses import dataclass
from urllib.parse import urlparse

import requests
from dotenv import load_dotenv


@dataclass(frozen=True)
class VideoData:
	title: str
	views: int
	likes: int
	comments: (
		int | None
	)  # I'm not too sure whether this represents the number of comments or all the comments
	publishedAt: str
	duration: str


BASE_URL: str = "https://youtube.googleapis.com/youtube/v3/videos"
API_KEY: str = ""


def load_env_variables() -> None:
	load_dotenv()
	API_KEY = os.getenv("API_KEY")
	if not API_KEY:
		raise SystemExit("API KEY IS NOT FOUND. CHECK YOUR .ENV FILE")


def get_video_id(url: str) -> str | None:
	url = url.strip()
	if not url.startswith(("http://", "https://")):
		url = "https://" + url
	parts = urlparse(url)
	if parts.netloc.lower() not in ("youtube.com", "www.youtube.com", "m.youtube.com"):
		return
	match = re.fullmatch(r"/shorts/([A-Za-z0-9_-]{11})/?", parts.path)
	if match:
		return match.group(1)
	else:
		return


def get_short_stats(video_id: str | None) -> VideoData | RuntimeError:
	if video_id is None:
		return RuntimeError()

	load_env_variables()
	params = {
		"part": "snippet,statistics,contentDetails",
		"id": video_id,
		"key": API_KEY,
	}
	response = requests.get(BASE_URL, params=params, timeout=10)
	data = response.json()
	if response.status_code != 200:
		return RuntimeError(data["error"]["message"])

	items = data.get("items", [])
	video = items[0]
	snippet = video.get("snippet", {})
	stats = video.get("statistics", [])
	details = video.get("contentDetails", {})

	return VideoData(
		title=snippet.get("title"),
		views=stats.get("viewCount"),
		likes=stats.get("likeCount"),
		comments=stats.get("commentCount"),
		publishedAt=snippet.get("publishedAt"),
		duration=details.get("duration"),
	)
