# CDHMA – Installation and Usage Guide

## Environment Requirements

* Python 3.8.8
* PyTorch 2.0.1
* Other dependencies: see details in the repository’s `requirements.txt`

---

## Installation

1. **Create a virtual environment** (recommended: use `conda` or `venv`):

   *With **conda**:*

   ```bash
   conda create -n cdformer python=3.8.8
   conda activate cdformer
   ```

   *With **venv**:*

   ```bash
   python3.8 -m venv cdformer_env
   source cdformer_env/bin/activate    # Linux/Mac
   cdformer_env\Scripts\activate       # Windows
   ```

2. **Install required packages**:

   ```bash
   pip install -r requirements.txt
   ```

3. **Verify PyTorch installation**:
   Ensure that the installed version is compatible and GPU support is available if you plan to use GPU acceleration.

---

## Data Preparation

### 1. DF2K Dataset

* Download **DIV2K**: [https://data.vision.ee.ethz.ch/cvl/DIV2K/](https://data.vision.ee.ethz.ch/cvl/DIV2K/)
* Download **Flickr2K**: [http://cv.snu.ac.kr/research/EDSR/Flickr2K.tar](http://cv.snu.ac.kr/research/EDSR/Flickr2K.tar)
* Merge all HR (high-resolution) images from both datasets into:

  ```
  current_path/data/DF2K/HR
  ```

### 2. Benchmark / Test Datasets

* Includes: **Set5, Set14, Urban100, BSDS100, Manga109**
* Download: [Here](https://drive.google.com/drive/folders/1pRmhEmmY-tPF7uH8DuVthfHoApZWJ1QU?usp=sharing)
* Place HR/LR data into:

  ```
  current_path/data/benchmark
  ```
* ⚠️ The names of sub-folders must exactly match the names used in scripts (`Set5`, `Urban100`, etc.).

---

## Training

* **Continue training from a checkpoint (if available):**

  ```bash
  python main.py --start_epoch <checkpoint> --resume <checkpoint> --epochs_encoder 300 --epochs_sr 300
  ```

  > Note: Adjust the `dir_data` variable in `option.py` or your bash script to correctly point to the `DF2K` dataset directory.

* **Train from scratch:**

  ```bash
  python main.py --start_epoch 0 --resume 0 --epochs_encoder 300 --epochs_sr 300
  ```

  > Again, ensure that `dir_data` is set properly.

---

## Testing

1. Prepare test data as described above.
2. Download the pretrained model for the desired scale factor.
3. Run the appropriate test commands (use `--scale` to change upscaling factor, default = ×4):

   ```bash
   python test.py --data_test Urban100 --resume 600 --test_only
   python test.py --data_test Set14    --resume 600 --test_only
   python test.py --data_test Set5     --resume 600 --test_only
   python test.py --data_test BSDS100  --resume 600 --test_only
   python test.py --data_test manga109 --resume 600 --test_only
   ```

   > Before running, update the `dir_data` variable in the script to point to your dataset and model directories.

---

## Experimenting with Alternative Models

Inside the `extra files` directory, several model variants are provided:

* `transformer_og.py`: the original CDFormer implementation.
* `hma.py`: an HMA model implemented based on CDFormer pipeline.

To use one, simply copy and overwrite `transformer.py` with the desired file, then proceed with training or testing to compare performance across models.

---
### Acknowledgements

This code is built on:

* [DASR](https://github.com/The-Learning-And-Vision-Atelier-LAVA/DASR)
* [DAT](https://github.com/zhengchen1999/DAT)
* [DiffIR](https://github.com/Zj-BinXia/DiffIR)
* [CDFormer](https://github.com/I2-Multimedia-Lab/CDFormer/)

We thank the authors for sharing their excellent codebases.
