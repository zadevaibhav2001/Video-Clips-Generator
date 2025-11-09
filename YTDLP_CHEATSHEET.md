1. List Formats available for download           
```commandline
yt-dlp --list-formats https://youtu.be/8C44X-wA3pw
```

2. Download with audio+video
```commandline
yt-dlp -f 270+234 https://youtu.be/8C44X-wA3pw
```

3. Merge Audio and Video
```commandline
ffmpeg -i video.mp4 -i audio.mp4 -c copy output.mp4
```

4. Automatic chose best formats
```commandline
yt-dlp --cookies-from-browser chrome -f "bv*[ext=mp4]+ba[ext=m4a]/b[ext=mp4]" https://youtu.be/wkMihuiMh3Y 
```

5. Extract Audio from Video
```commandline
ffmpeg -i input.mp4 -q:a 0 -map a output.mp3

help:
-i input.mp4 → your input video file
-q:a 0 → sets best audio quality for variable bitrate
-map a → selects only the audio stream
output.mp3 → output audio file
```