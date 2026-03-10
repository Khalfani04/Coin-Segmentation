# Coin-Segmentation
This project uses classical image segmentation to detect and count coins in a photo. The challenge with overlapping objects is that simple thresholding merges them together. This pipeline solves that using morphological operations and the Watershed algorithm to separate touching coins and count each one individually.
