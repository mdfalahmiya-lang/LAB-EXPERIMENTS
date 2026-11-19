# Object Detection using a Pre-trained Model
# To detect objects (people) in an image using a pre-trained machine learning model.

import cv2
from skimage import data

if __name__ == "__main__":
    img = cv2.cvtColor(data.astronaut(), cv2.COLOR_RGB2BGR)
    hog = cv2.HOGDescriptor()
    hog.setSVMDetector(cv2.HOGDescriptor_getDefaultPeopleDetector())     # pre-trained people detector
    boxes, weights = hog.detectMultiScale(img, winStride=(8, 8), padding=(8, 8), scale=1.05)

    print('Image size:', img.shape[:2])
    print('Objects (people) detected:', len(boxes))
    for (x, y, w, h), s in zip(boxes, weights):
        print(f'  box=({x},{y},{w},{h}) confidence={float(s):.2f}')
        cv2.rectangle(img, (x, y), (x + w, y + h), (0, 255, 0), 2)
    cv2.imwrite('detected.png', img)
