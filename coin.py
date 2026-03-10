import cv2
import numpy as np

# Load image
image = cv2.imread('coins.png')
original = image.copy()

# Convert to grayscale
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# Apply Gaussian Blur
blur = cv2.GaussianBlur(gray, (9, 9), 0)

# Otsu Thresholding
ret, thresh = cv2.threshold(
    blur,
    0,
    255,
    cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU
)

# Morphological opening (remove noise)
kernel = np.ones((3, 3), np.uint8)
opening = cv2.morphologyEx(thresh, cv2.MORPH_OPEN, kernel, iterations=2)

# Sure background
sure_bg = cv2.dilate(opening, kernel, iterations=3)

# Distance transform
dist_transform = cv2.distanceTransform(opening, cv2.DIST_L2, 5)

# Threshold distance transform
ret, sure_fg = cv2.threshold(
    dist_transform,
    0.6 * dist_transform.max(),
    255,
    0
)

# Convert to uint8
sure_fg = np.uint8(sure_fg)

# Unknown region
unknown = cv2.subtract(sure_bg, sure_fg)

# Marker labeling
ret, markers = cv2.connectedComponents(sure_fg)

# Add 1 so background is not 0
markers = markers + 1

# Mark unknown regions as 0
markers[unknown == 255] = 0

# Apply watershed
markers = cv2.watershed(image, markers)

# Draw boundaries in red
image[markers == -1] = [0, 0, 255]

# Count coins
coin_count = len(np.unique(markers)) - 2
print("Number of coins detected:", coin_count)

# Show images
cv2.imshow("1. Original", original)
cv2.imshow("2. Threshold", thresh)
cv2.imshow("3. Distance Transform", dist_transform / dist_transform.max())
cv2.imshow("4. Final Segmentation", image)

cv2.waitKey(0)
cv2.destroyAllWindows()