from src.process.FinalProcess import FinalProcess
from PIL import Image
import cv2


processor = FinalProcess("C:/Users/massa/Documents/.Programacao/TRABALHO/src/images/TESTE.webp")
resultado = processor.execute()

img = resultado["final_image"]

grafico = resultado["histogram"]

# Converter BGR → RGB
img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

# Converter para PIL
img_pil = Image.fromarray(img_rgb)

img_pil.show()