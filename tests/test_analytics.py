from utils.analytics import get_short_stats, get_video_id


def test_analytics() -> None:
	video_url = "https://www.youtube.com/shorts/ZiOu5AAbp6g?feature=share"
	data = get_short_stats(get_video_id(video_url))

	print(data)
	assert data is not None, "Video not found. It may be private or deleted."


def test_video_id() -> None:
	video_url = "https://www.youtube.com/shorts/ZiOu5AAbp6g?feature=share"
	video_id = get_video_id(video_url)

	assert video_id == "ZiOu5AAbp6g"
