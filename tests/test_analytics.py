# you can write a test to see, I would put like an assert == to some predefined VideoData or however you decide to do it but try to write a test at least
from utils.analytics import get_short_stats, get_video_id


def test_analytics() -> None:
	video_id = get_video_id("https://www.youtube.com/shorts/ZiOu5AAbp6g?feature=share")
	assert video_id == "ZiOu5AAbp6g"
	data = get_short_stats(video_id)
	print(data)
	assert data is not None, "Video not found. It may be private or deleted."
