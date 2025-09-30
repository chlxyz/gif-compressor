import os
from moviepy.editor import VideoFileClip
from PIL import Image

TARGET_SIZE_MB = 10
TARGET_SIZE_BYTES = TARGET_SIZE_MB * 1024 * 1024

def compress_gif(input_path, output_path, target_size_bytes=TARGET_SIZE_BYTES, min_fps=5):
    clip = VideoFileClip(input_path)
    fps = clip.fps
    width, height = clip.size

    def file_size(path):
        return os.path.getsize(path) if os.path.exists(path) else float('inf')

    temp_path = output_path
    iteration = 0
    scale_factor = 0.9  # how much to reduce resolution each loop

    print(f"Original size: {file_size(input_path)/1e6:.2f} MB")

    while True:
        iteration += 1
        print(f"\n--- Compression Round {iteration} ---")
        print(f"FPS: {fps}, Resolution: {width}x{height}")

        resized = clip.resize((width, height)).set_fps(fps)
        resized.write_gif(temp_path, program='ffmpeg', fuzz=2)

        current_size = file_size(temp_path)
        print(f"Compressed size: {current_size/1e6:.2f} MB")

        if current_size <= target_size_bytes:
            print("✅ Target size reached!")
            break

        if fps > min_fps:
            fps = max(min_fps, fps * 0.9)
        else:
            width = int(width * scale_factor)
            height = int(height * scale_factor)

        if width < 100 or height < 100:
            print("⚠️ Warning: GIF too small to compress further.")
            break

    clip.close()

if __name__ == "__main__":
    input_gif = "gif.gif"
    output_gif = "output_compressed.gif"
    compress_gif(input_gif, output_gif)
