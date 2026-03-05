from moviepy import VideoFileClip, concatenate_videoclips

# define videos with timestamps (start, end)
videos = [
    ("25_feb_full_stream.mp4", 40, 90),      # from 00:05 to 00:15

]

clips = []

for file, start, end in videos:
    clip = VideoFileClip(file).subclipped(start, end)
    clips.append(clip)

final_clip = concatenate_videoclips(clips, method="compose")

final_clip.write_videofile("merged_video.mp4")