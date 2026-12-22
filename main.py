import json
import os
import re
from urllib.parse import urlparse

import requests
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("API_KEY")
if not API_KEY:
	raise SystemExit("YO API KEY AINT FOUND CUH, CHECK YO .ENV FILE")

stats_url = "https://youtube.googleapis.com/youtube/v3/videos:batchGetStats"


def get_video_id(url):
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


def ask_short():
	while True:
		video_id = get_video_id(input("Paste a Youtube Shorts URL: "))
		if video_id:
			return video_id
		else:
			print("THIS AINT A URL KIDDO")


def get_short_stats(video_id):
	params = {
		"part": "snippet,statistics,contentDetails",
		"id": video_id,
		"key": API_KEY,
	}
	response = requests.get(stats_url, params=params, timeout=10)
	return response.json()


if __name__ == "__main__":
	video_id = ask_short()
	data = get_short_stats(video_id)
	print(json.dumps(data, indent=2))
