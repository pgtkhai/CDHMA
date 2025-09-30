import os
from PIL import Image

# Paths to datasets
DATASET_PATHS = {
    "DF2K": "DF2K/HR",
    "BSD100": "benchmark/BSDS100/HR",
    "Urban100": "benchmark/urban100/HR",
    "Manga109": "benchmark/manga109/HR",
    "Set5": "benchmark/Set5/HR",
    "Set14": "benchmark/Set14/HR"
}

def get_image_size_range(folder_path):
    """Return min and max image sizes in (width, height) for the given folder."""
    widths, heights = [], []
    for fname in os.listdir(folder_path):
        fpath = os.path.join(folder_path, fname)
        if os.path.isfile(fpath) and fname.lower().endswith(('.png', '.jpg', '.jpeg', '.bmp', '.tiff')):
            try:
                with Image.open(fpath) as img:
                    w, h = img.size
                    widths.append(w)
                    heights.append(h)
            except Exception as e:
                print(f"Could not read {fpath}: {e}")
    
    if widths and heights:
        return (min(widths), min(heights)), (max(widths), max(heights))
    else:
        return None, None

if __name__ == "__main__":
    for name, path in DATASET_PATHS.items():
        min_size, max_size = get_image_size_range(path)
        if min_size and max_size:
            print(f"{name} dataset:")
            print(f"  Min size: {min_size[0]}x{min_size[1]}")
            print(f"  Max size: {max_size[0]}x{max_size[1]}")
        else:
            print(f"{name} dataset: No images found or unable to read images.")
