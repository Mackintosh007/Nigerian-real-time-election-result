import cv2
import numpy as np

def preprocess_image(path):
    img = cv2.imread(path)

    # resize large images
    h, w = img.shape[:2]
    if w > 2000:
        scale = 2000 / w
        img = cv2.resize(img, None, fx=scale, fy=scale)

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # increase contrast
    gray = cv2.equalizeHist(gray)

    # remove noise
    blur = cv2.GaussianBlur(gray, (5,5), 0)

    # adaptive threshold
    thresh = cv2.adaptiveThreshold(
        blur, 255,
        cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
        cv2.THRESH_BINARY,
        11, 2
    )

    return img, thresh
