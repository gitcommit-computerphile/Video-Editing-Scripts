import subprocess

input_video = "Speed Detection Visualized Lab.mp4"
output_video = "compressed.mp4"

command = [
    "ffmpeg",
    "-i", input_video,
    "-vcodec", "libx264",
    "-crf", "28",          # compression level (lower = better quality)
    "-preset", "slow",    # better compression
    "-acodec", "aac",
    "-b:a", "128k",
    output_video
]

subprocess.run(command)