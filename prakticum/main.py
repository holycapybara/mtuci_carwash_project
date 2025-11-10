from ultralytics import YOLO
from obtaining_image import get_image_for_recognition

get_image_for_recognition()

model = YOLO('yolov8n.pt')

results = model('lane_snapshot_new.jpg')

car_count = sum(1 for box in results[0].boxes if results[0].names[int(box.cls)] in ["car", "truck"])
print("Number of cars:", car_count)
