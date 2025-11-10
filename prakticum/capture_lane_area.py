import cv2, datetime, os
import time
from selenium import webdriver
import numpy as np
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options

VIDEO_SOURCE = "https://public.ivideon.com/camera/100-CuvuWKXET3wZg2N99hs3FI/65536/"
CROP_REGION = (250, 70, 700, 850)
OUTPUT_DIR = "snapshots"
os.makedirs(OUTPUT_DIR, exist_ok=True)

def capture_snapshot():
    options = Options()
    options.add_argument("--headless")
    options.add_argument("--window-size=1280,720")
    service = Service()

    driver = webdriver.Chrome(service=service, options=options)
    driver.get(VIDEO_SOURCE)

    time.sleep(10)


    png = driver.get_screenshot_as_png()

    image = np.frombuffer(png, dtype=np.uint8)
    frame = cv2.imdecode(image, cv2.IMREAD_COLOR)

    x, y, w, h = CROP_REGION
    cropped = frame[y:y+h, x:x+w]

    cv2.imwrite("lane_snapshot.jpg", cropped)
    print("📸 Saved lane_snapshot.jpg")

    driver.quit()

    image = cv2.imread("lane_snapshot.jpg")

    x1, y1, x2, y2 =(500, 0, 700, 80)
    cv2.rectangle(image, (x1, y1), (x2, y2), (0, 0, 0), -1)  # -1 for filled rectangle

    cv2.imwrite("lane_snapshot_new.jpg", image)

    return "lane_snapshot_new.jpg"