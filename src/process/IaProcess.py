from ultralytics import YOLO
import cv2

class IaProcess:
    def __init__(self, image_path):
        self.image_path = image_path
        self.model = YOLO("yolov8n.pt")
        
    def detect(self):
        img = cv2.imread(self.image_path)
        
        results = self.model(img, conf=0.25)
        
        annotated = results[0].plot()
        
        count = 0
        
        for box in results[0].boxes:
            cls = int(box.cls[0])
            name = self.model.names[cls]
            if name == "person":
                count += 1
        
        cv2.imshow("Destecção IA", annotated)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
        
        print("Detecção concluída.")
        print(f"Total de pessoas detectadas: {count}")
        
        return {
            "results": results, 
            "count": count,
            "annotated": annotated
            }


