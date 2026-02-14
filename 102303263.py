import sys
import os
from pytube import Search, YouTube
from moviepy.editor import AudioFileClip, concatenate_audioclips

if len(sys.argv) != 5:
    print("Usage: python program.py <SingerName> <NumberOfVideos> <AudioDuration> <OutputFileName>")
    sys.exit(1)

singer = sys.argv[1]
n = int(sys.argv[2])
duration = int(sys.argv[3])
output = sys.argv[4]

if n <= 10 or duration <= 20:
    print("Invalid input")
    sys.exit(1)

os.makedirs("videos", exist_ok=True)
os.makedirs("audios", exist_ok=True)

results = Search(singer).results[:n]
clips = []

for i, v in enumerate(results):
    yt = YouTube(v.watch_url)
    stream = yt.streams.filter(only_audio=True).first()
    vp = stream.download(output_path="videos", filename=f"v{i}.mp4")
    audio = AudioFileClip(vp).subclip(0, duration)
    ap = f"audios/a{i}.mp3"
    audio.write_audiofile(ap, verbose=False, logger=None)
    clips.append(AudioFileClip(ap))

final = concatenate_audioclips(clips)
final.write_audiofile(output)
