import os
import subprocess
import json

def get_video_info(file_path):
    cmd = [
        "ffprobe",
        "-v", "error",
        "-select_streams", "v:0",
        "-show_entries", "stream=codec_name,width,height,bit_rate,r_frame_rate",
        "-show_entries", "format=duration",
        "-of", "json",
        file_path
    ]
    result = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if result.returncode != 0:
        print(f"❌ ffprobe failed for {file_path}")
        return None
    return json.loads(result.stdout)

def compare_info(source_info, clip_info, clip_name):
    if not source_info or not clip_info:
        print(f"❌ Skipping comparison for {clip_name}")
        return

    src_stream = source_info["streams"][0]
    clip_stream = clip_info["streams"][0]

    checks = [
        ("Codec", src_stream["codec_name"], clip_stream["codec_name"]),
        ("Resolution", f'{src_stream["width"]}x{src_stream["height"]}', f'{clip_stream["width"]}x{clip_stream["height"]}'),
        ("Frame rate", src_stream["r_frame_rate"], clip_stream["r_frame_rate"]),
    ]

    print(f"\n📂 Comparing clip: {clip_name}")
    all_ok = True
    for label, src_val, clip_val in checks:
        if src_val == clip_val:
            print(f"✅ {label}: {src_val}")
        else:
            print(f"❌ {label} mismatch! Source: {src_val}, Clip: {clip_val}")
            all_ok = False

    # Compare duration loosely (±0.5s tolerance)
    src_dur = float(source_info["format"]["duration"])
    clip_dur = float(clip_info["format"]["duration"])
    if abs(clip_dur) < 0.5:
        print(f"⚠️ Clip duration too short: {clip_dur:.2f}s (maybe corrupted?)")
        all_ok = False
    else:
        print(f"🕒 Clip duration: {clip_dur:.2f}s")

    print("✅ Match" if all_ok else "❌ Mismatch found")

def verify_clips(source_video, clips_folder):
    source_info = get_video_info(source_video)

    for file in os.listdir(clips_folder):
        if file.lower().endswith(".mp4"):
            clip_path = os.path.join(clips_folder, file)
            clip_info = get_video_info(clip_path)
            compare_info(source_info, clip_info, file)

# Example usage
if __name__ == "__main__":
    SOURCE_VIDEO = "input.mp4"
    CLIPS_FOLDER = "clips"

    verify_clips(SOURCE_VIDEO, CLIPS_FOLDER)
