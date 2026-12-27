import json
import os
import re
from urllib.parse import urlparse

import requests
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("API_KEY")
if not API_KEY:
	raise SystemExit("API KEY IS NOT FOUND. CHECK YOUR .ENV FILE")

base_url = "https://youtube.googleapis.com/youtube/v3/videos"


def get_video_id(url : str) -> str | None:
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


def ask_short() -> str:
	while True:
		video_id = get_video_id(input("Paste a Youtube Shorts URL: "))
		if video_id:
			return video_id
		else:
			print("THIS IS NOT A VALID URL")


def get_short_stats(video_id: any) -> dict[str,any]:
	params = {
		"part": "snippet,statistics,contentDetails",
		"id": video_id,
		"key": API_KEY,
	}
	response = requests.get(base_url, params=params, timeout=10)
	data = response.json()
	if response.status_code != 200:
		raise RuntimeError(data["error"]["message"])
	items = data.get("items", [])
	video = items[0]
	snippet = video.get("snippet", {})
	stats = video.get("statistics", [])
	details = video.get("contentDetails", {})
	return {
		"title": snippet.get("title"),
		"views": stats.get("viewCount"),
		"likes": stats.get("likeCount"),
		"comments": stats.get("commentCount"),
		"publishAt": snippet.get("publishedAt"),
		"duration": details.get("duration"),
	}


if __name__ == "__main__":
	video_id = ask_short()
	data = get_short_stats(video_id)
	print(json.dumps(data, indent=2))
	if data is None:
		print("Video not found. It may be private or deleted.")
		