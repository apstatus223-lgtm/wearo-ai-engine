from ultralytics import YOLO

model = YOLO("yolov8n.pt")

def detect_person(image_path):
    results = model(image_path, save=True)
    return results