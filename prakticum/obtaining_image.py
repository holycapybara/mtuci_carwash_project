from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
import time
import cv2
import numpy as np

def get_image_for_recognition():
    # URL of your Ivideon embed
    URL = "https://public.ivideon.com/camera/100-CuvuWKXET3wZg2N99hs3FI/65536/"

    # Configure headless Chrome
    options = Options()
    options.add_argument("--headless")
    options.add_argument("--window-size=1280,720")
    service = Service()

    driver = webdriver.Chrome(service=service, options=options)
    driver.get(URL)

    # Wait for the page to load
    time.sleep(10)

    # Wait for video to start

    # Take screenshot
    png = driver.get_screenshot_as_png()

    # Convert PNG → OpenCV image
    image = np.frombuffer(png, dtype=np.uint8)
    frame = cv2.imdecode(image, cv2.IMREAD_COLOR)

    # Crop to your region
    x, y, w, h = (250, 70, 700, 850)
    cropped = frame[y:y+h, x:x+w]

    cv2.imwrite("lane_snapshot.jpg", cropped)
    print("📸 Saved lane_snapshot.jpg")

    driver.quit()

    image = cv2.imread("lane_snapshot.jpg")

    x1, y1, x2, y2 =(500, 0, 700, 80)
    cv2.rectangle(image, (x1, y1), (x2, y2), (0, 0, 0), -1)  # -1 for filled rectangle

    cv2.imwrite("lane_snapshot_new.jpg", image)