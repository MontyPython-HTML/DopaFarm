from dataclasses import dataclass

# The analytics pulling will go here. All the pulling data from youtube (for now) and that kind of fun stuff.

@dataclass(frozen=True)
class VideoData:
  # TODO: Vijay
  title: str
  views: int
  likes: int
  # This is just a small snippet of what you should put for the class I'm not going to tell you how to do your job 

def get_video_analytics(video: str) -> VideoData | None:
  # TODO 
  return None