from PIL import Image, ImageFilter
import matplotlib.pyplot as plt

class ImageProcess:
    def __init__(self, image):
        self.image = image

    def load_image(self):
        image = Image.open(self.image)
        return image

    def process_image(self):
        #Etapa 2
        image = self.load_image()

        gray = image.convert('L')

        blur = gray.filter(ImageFilter.BLUR)

        edges = blur.filter(ImageFilter.FIND_EDGES)

        print("Processamento concluído.")

        edges.show()

        return edges
            

    def analyze_colors(self):
        #Etapa 3

        image = self.load_image()

        hsv = image.convert("HSV")

        h, s, v = hsv.split()

        s_enchanced = s.point(lambda i: min(255, i * 1.5))

        hsv_mod = Image.merge("HSV", (h, s_enchanced, v))
        
        rgb_mod = hsv_mod.convert("RGB")

        rgb_mod.show()

        return {
            "hsv": hsv,
            "rgb_mod": rgb_mod
        }
    
    def histogram(self):
        image = self.load_image()

        # Converter para escala de cinza
        gray = image.convert("L")

        # Gerar histograma
        hist = gray.histogram()

        # Exibir histograma
        plt.figure(figsize=(8, 4))
        plt.plot(hist)
        plt.title("Histograma da Imagem")
        plt.xlabel("Níveis de cinza")
        plt.ylabel("Quantidade de pixels")
        plt.xlim([0, 255])
        plt.show()

        # Interpretação básica da iluminação
        if sum(hist[:86]) > sum(hist[170:256]):
            print("A imagem está mais escura.")
        elif sum(hist[170:256]) > sum(hist[:86]):
            print("A imagem está mais clara.")
        else:
            print("A imagem possui iluminação equilibrada.")

        return hist

    def binarization(self, threshold=128):
        image = self.load_image()

        # Converter para escala de cinza
        gray = image.convert("L")

        # Aplicar threshold (binarização)
        binary = gray.point(lambda p: 255 if p > threshold else 0)

        # Mostrar resultado
        binary.show(title="Imagem Binarizada")

        print(f"Binarização aplicada com threshold = {threshold}")

        return binary