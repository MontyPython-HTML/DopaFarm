# you can write a test to see, I would put like an assert == to some predefined VideoData or however you decide to do it but try to write a test at least
def test_analytics() -> None:
	video_id = ask_short()
	data = get_short_stats(video_id)
	print(json.dumps(data, indent=2))
	if data is None:
		print("Video not found. It may be private or deleted.")
	pass
