import cv2
import numpy as np
import time

cap = cv2.VideoCapture(0)
cap.set(3, 640)
cap.set(4, 480)

canvas = None
x1, y1 = 0, 0
draw_color = (0, 255, 255)

lower = np.array([20, 100, 100])
upper = np.array([35, 255, 255])

delay = 0.05

print("🎨 Air Canvas started! Use your yellow remote to draw in the air.")
print("🧹 Press 'c' or click CLEAR | 🚪 Press 'Esc' or click EXIT")

click_x, click_y = -1, -1
def mouse_click(event, x, y, flags, param):
    global click_x, click_y
    if event == cv2.EVENT_LBUTTONDOWN:
        click_x, click_y = x, y

cv2.namedWindow('Air Canvas')
cv2.setMouseCallback('Air Canvas', mouse_click)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)
    if canvas is None:
        canvas = np.zeros_like(frame)

    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    mask = cv2.inRange(hsv, lower, upper)
    mask = cv2.erode(mask, None, iterations=2)
    mask = cv2.dilate(mask, None, iterations=2)

    cnts, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    if cnts and cv2.contourArea(max(cnts, key=cv2.contourArea)) > 1000:
        c = max(cnts, key=cv2.contourArea)
        x2, y2, w, h = cv2.boundingRect(c)
        center = (x2 + w // 2, y2 + h // 2)

        if x1 == 0 and y1 == 0:
            x1, y1 = center
        else:
            cv2.line(canvas, (x1, y1), center, draw_color, 5)
            x1, y1 = center
    else:
        x1, y1 = 0, 0

    merged = cv2.add(frame, canvas)
    cv2.rectangle(merged, (10, 10), (140, 60), (0, 0, 255), -1)
    cv2.putText(merged, 'CLEAR', (30, 45), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)
    cv2.rectangle(merged, (500, 10), (630, 60), (0, 128, 0), -1)
    cv2.putText(merged, 'EXIT', (530, 45), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)

    if click_x != -1 and click_y != -1:
        if 10 <= click_x <= 140 and 10 <= click_y <= 60:
            canvas = np.zeros_like(frame)
            print("🧹 Canvas cleared!")
        elif 500 <= click_x <= 630 and 10 <= click_y <= 60:
            print("🚪 Exit button clicked.")
            break
        click_x, click_y = -1, -1

    key = cv2.waitKey(1) & 0xFF
    if key == ord('c'):
        canvas = np.zeros_like(frame)
        print("🧹 Canvas cleared!")
    elif key == 27:
        break

    cv2.imshow('Air Canvas', merged)
    cv2.imshow('Mask', mask)
    time.sleep(delay)

cap.release()
cv2.destroyAllWindows()
print("✅ Air Canvas closed.")
