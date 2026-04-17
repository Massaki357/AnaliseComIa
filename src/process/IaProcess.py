from ultralytics import YOLO
import cv2

class IaProcess:
    def __nit__(self, image_path):
        self.image_path = image_path
        self.model = YOLO("yolov8n.pt")
        
    def detect(self):
        img = cv2.imread(self.image_path)
        
        results = self.model(img)
        
        annotated = results[0].plot()
        
        cv2.imshow("Destecção IA", annotated)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
        
        print("Detecção concluída.")
        
        return results


