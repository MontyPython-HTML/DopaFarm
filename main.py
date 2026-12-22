import json
import os

import requests
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("API_KEY")
if not API_KEY:
	raise SystemExit("YO API KEY AINT FOUND CUH, CHECK YO .ENV FILE")
input_url = input(
	"Enter your shorts URL: "
)  ## example: https://frenchmanwantstopay.com
print("Your GOD DAMN url: ", {input_url})
stats_url = "https://youtube.googleapis.com/youtube/v3/videos:batchGetStats"


def get_video_id(url):
	url = url.strip()


def ask_short():
	while True:
		video_id = get_video_id(input("Paste a Youtube Shorts URL"))
		if video_id:
			return video_id
		else:
			print("THIS AINT A URL KIDDO")


def get_short_stats(video_id):
	response = requests.get(stats_url, timeout=10)

	return response.json()


if __name__ == "__main__":
	video_id = ask_short()
	data = get_short_stats(video_id)
	print(json.dumps(data, indent=2))
