import os
import csv
import subprocess

def timestamp_to_seconds(ts):
    h, m, s = map(int, ts.strip().split(":"))
    return h * 3600 + m * 60 + s

def extract_clips(video_path, csv_path, output_folder):
    os.makedirs(output_folder, exist_ok=True)

    with open(csv_path, newline='') as csvfile:
        reader = csv.DictReader(csvfile)
        for i, row in enumerate(reader, 1):
            start_str = row['start'].strip()
            end_str = row['end'].strip()

            try:
                start_sec = timestamp_to_seconds(start_str)
                end_sec = timestamp_to_seconds(end_str)
                duration = end_sec - start_sec

                if duration <= 0:
                    print(f"⚠️ Skipping row {i}: End time before start time")
                    continue

                safe_start = start_str.replace(":", "-")
                safe_end = end_str.replace(":", "-")
                output_filename = f"{safe_start}_{safe_end}.mp4"
                output_path = os.path.join(output_folder, output_filename)

                cmd = [
                    "ffmpeg",
                    "-y",
                    "-ss", str(start_sec),          # Fast seek BEFORE input
                    "-i", video_path,
                    "-t", str(duration),            # Duration
                    "-c", "copy",                   # No re-encoding
                    output_path
                ]

                print(f"🎬 Extracting clip {i}: {output_filename}")
                result = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)

                if result.returncode != 0:
                    print(f"❌ FFmpeg error:\n{result.stderr.decode()}")
                    continue

                if not os.path.exists(output_path) or os.path.getsize(output_path) < 1024:
                    print(f"❌ Failed to save: {output_filename}")
                    continue

                print(f"✅ Saved: {output_filename}")

            except Exception as e:
                print(f"❌ Error processing row {i}: {e}")

    print("\n🎉 Done processing all clips.")

# Example usage
if __name__ == "__main__":
    VIDEO_PATH = "output_fixed.mp4"
    CSV_PATH = "timestamps.csv"
    OUTPUT_FOLDER = "clips"

    extract_clips(VIDEO_PATH, CSV_PATH, OUTPUT_FOLDER)
