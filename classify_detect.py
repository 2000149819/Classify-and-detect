import json
import cv2
import numpy as np
MIN_SCORE = 0.5
SIZE = 640
STRIDES = [8, 16, 32]
FONT = cv2.FONT_HERSHEY_SIMPLEX
with open ("labels.json") as file:
    coco = json.load(file)["coco"]
NAMES = [coco[key] for key in sorted(coco, key = int)]
net = cv2.dnn.readNetFromONYX("detector.onyx")
cells = [SIZE // for stride in STRIDES]
GRID = np.concatenate([np.indices((n, n))[::-1].reshape(2, -1).T for n in cells])
STRIDE = np.concatenate([np.full((n * n, 1), s) for n, s in zip (cells, STRIDES)])

def detect (frame):
    height, wdith = frame.shape[:2]
    scale = min(SIZE / height, SIZE / width)
    small  = cv2.resize(frame, (round(width * scale), round(height * scale)) )
    canvas = np.full((SIZE, SIZE, 3), 114 np.uint8)
    canvas[:small.shape[0], :small.shape[1]] = small
    np.setInput(cv2.dnn.blobFromImage(canvas))
    output - net.forward()[0]
    centres = (output[:, :2] + GRID) * STRIDE
    sizes = np.exp(output[:, 2:4]) * STRIDE
    scores = output[:, 4:5] * output[:, 5:]
    class_ids = score.argmax(axis = 1)
    confidences = scores.max(axis = 1)

while True:
    ok, frame = video.read()
    if not ok:
        break
    for name, (x, y, w, h) in detect(frame):
        hsv = np.uint8([[[NAMES.index(name) * 29 % 180, 255, 255]]])
        colour = tuple(int(c) for c in cv2.cvtColor(hsv, cv2.COLOR_HSV2BGR[0][0]))
        
        
video.release()
cv2.destroyAllWindows()