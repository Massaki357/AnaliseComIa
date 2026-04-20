from src.process.imageProcess import ImageProcess
from src.process.IaProcess import IaProcess

class FinalProcess:
    def __init__(self, image_path):
        self.image_path = image_path
        self.image_processor = ImageProcess(image_path)
        self.ia_processor = IaProcess(image_path)

    def _interpret_intensity(self, hist):
        dark_pixels = sum(hist[:86])
        bright_pixels = sum(hist[170:256])

        if dark_pixels > bright_pixels:
            return "Imagem escura"
        elif bright_pixels > dark_pixels:
            return "Imagem clara"
        return "Iluminação equilibrada"

    def _get_image_type(self):
        image = self.image_processor.load_image()
        return image.mode  # RGB, L, RGBA etc.

    def execute(self):
        # Etapa 2
        edges = self.image_processor.process_image()

        # Etapa 3
        color_data = self.image_processor.analyze_colors()

        # Etapa 4
        hist = self.image_processor.histogram()
        intensity = self._interpret_intensity(hist)

        # Etapa 5
        binary = self.image_processor.binarization()

        # Etapa 6
        ia_data = self.ia_processor.detect()

        # Etapa 7
        final_data = {
            "final_image": ia_data["annotated"],
            "detected_objects": ia_data["count"],
            "intensity": intensity,
            "image_type": self._get_image_type(),
            "edges": edges,
            "hsv": color_data["hsv"],
            "rgb_mod": color_data["rgb_mod"],
            "binary": binary,
            "histogram": hist
        }

        print("\n===== RESULTADO FINAL =====")
        print(f"Objetos detectados: {final_data['detected_objects']}")
        print(f"Intensidade: {final_data['intensity']}")
        print(f"Tipo de imagem: {final_data['image_type']}")

        return final_data