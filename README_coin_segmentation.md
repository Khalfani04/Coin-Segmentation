# 🪙 Coin Detection & Counting — Watershed Segmentation

> Counts coins in an image by separating overlapping objects using the Watershed algorithm — no neural networks needed.

---

## Overview

This project uses classical image segmentation to detect and count coins in a photo. The challenge with overlapping objects is that simple thresholding merges them together. This pipeline solves that using morphological operations and the Watershed algorithm to separate touching coins and count each one individually.

---

## Tech Stack

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![OpenCV](https://img.shields.io/badge/OpenCV-5C3EE8?style=flat-square&logo=opencv&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=flat-square&logo=numpy&logoColor=white)

---

## How It Works

1. **Grayscale + Blur** — Reduces noise before thresholding
2. **Otsu Thresholding** — Automatically finds the optimal binary threshold
3. **Morphological Opening** — Removes small noise from the binary image
4. **Distance Transform** — Finds the center of each coin (furthest point from background)
5. **Sure Foreground / Background** — Defines definite coin regions and background
6. **Watershed** — Separates touching coins by treating the distance map as a topographic surface
7. **Count** — Each unique marker = one coin

---

## How to Run

```bash
git clone https://github.com/Khalfani04/coin-segmentation
cd coin-segmentation
pip install opencv-python numpy
python coin.py
```

> Place your coin image in the same directory as `coin.py` and name it `coins.png`.

---

## Output

```
Number of coins detected: X
```

Four windows are displayed:
- Original image
- Otsu threshold mask
- Distance transform map
- Final segmentation with red boundaries between coins

---

## What I Learned

- How the Watershed algorithm works as a topographic segmentation technique
- How morphological operations (opening, dilation) clean up binary images
- How distance transforms can locate object centers without deep learning

---

## Contact

**Khalfani Norman** · [LinkedIn](https://www.linkedin.com/in/YOUR-LINKEDIN) · [GitHub](https://github.com/Khalfani04)
