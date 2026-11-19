# Image Segmentation using Computer Vision
# To separate objects from the background in an image using image segmentation techniques.

import cv2, numpy as np

if __name__ == "__main__":
    np.random.seed(0)
    img = np.full((200, 300, 3), 40, np.uint8)                 # synthetic image: dark background, 3 bright objects
    cv2.circle(img, (60, 60), 30, (220, 220, 220), -1)
    cv2.rectangle(img, (130, 40), (200, 110), (200, 200, 200), -1)
    cv2.circle(img, (230, 150), 25, (210, 210, 210), -1)
    img = cv2.add(img, np.random.randint(0, 30, img.shape, dtype=np.uint8))   # add noise

    gray = cv2.GaussianBlur(cv2.cvtColor(img, cv2.COLOR_BGR2GRAY), (5, 5), 0)
    t, mask = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)       # Otsu thresholding
    n, labels, stats, cent = cv2.connectedComponentsWithStats(mask)

    print('Otsu threshold value :', t)
    print('Foreground pixels    :', int((mask == 255).sum()), 'of', mask.size)
    print('Objects segmented    :', n - 1)
    for i in range(1, n):
        x, y, w, h, area = stats[i]
        print(f'  Object {i}: bbox=({x},{y},{w},{h}) area={area} centroid=({cent[i][0]:.0f},{cent[i][1]:.0f})')

    Z = img.reshape(-1, 3).astype(np.float32)                                          # K-means segmentation
    _, lab, centers = cv2.kmeans(Z, 2, None, (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 20, 1.0), 3, cv2.KMEANS_PP_CENTERS)
    print('K-means cluster centres (BGR):', centers.astype(int).tolist())
    print('Pixels per cluster:', np.bincount(lab.ravel()).tolist())
    cv2.imwrite('segmented.png', mask)
    print('Saved segmented.png')
