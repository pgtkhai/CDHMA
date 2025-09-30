import os
import numpy as np
import torch
from PIL import Image
import csv

pt_dir = 'data/DF2K/bin/HR'
img_dir = 'data/DF2K/HR'
output_csv = 'tensor_image_match.csv'

# Step 1: Load all tensors and map by name
tensor_map = {}

for fname in os.listdir(pt_dir):
    if not fname.endswith('.pt'):
        continue
    fpath = os.path.join(pt_dir, fname)
    data = np.load(fpath, allow_pickle=True, encoding='bytes')
    entry = data[0]
    name = entry['name']
    tensor_shape = entry['image'].shape
    tensor_map[name] = tensor_shape

# Step 2: Match with image files
rows = [("name", "tensor_size", "image_size")]

for fname in os.listdir(img_dir):
    if not fname.lower().endswith(('.png', '.jpg', '.jpeg', '.bmp')):
        continue
    name = os.path.splitext(fname)[0]
    fpath = os.path.join(img_dir, fname)

    try:
        with Image.open(fpath) as img:
            img = img.convert("RGB")  # ensure 3 channels
            width, height = img.size
            image_shape = (height, width, 3)
    except Exception as e:
        print(f"Failed to read image {fname}: {e}")
        continue

    tensor_shape = tensor_map.get(name)
    if tensor_shape:
        rows.append((name, str(tensor_shape), str(image_shape)))
    else:
        print(f"[WARNING] No tensor found for image '{name}'")

# Step 3: Write CSV
with open(output_csv, mode='w', newline='') as f:
    writer = csv.writer(f)
    writer.writerows(rows)

print(f"\n✅ Done! Output written to: {output_csv}")