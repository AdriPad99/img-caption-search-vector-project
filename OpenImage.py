from PIL import Image

def open_image(path: str):
    
    img = Image.open(path)
    img.show()