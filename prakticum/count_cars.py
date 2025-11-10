from ultralytics import YOLO

model = YOLO("yolov8n.pt")

def count_cars_in_image(image_path):
    results = model(image_path)
    names = results[0].names
    count = sum(1 for box in results[0].boxes if names[int(box.cls)] in ["car", "truck", "bus"])
    return count