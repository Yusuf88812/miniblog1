
import os
from PIL import Image, ImageDraw

def create_default_image():
    if not os.path.exists('media'):
        os.makedirs('media')
    
    img = Image.new('RGB', (300, 300), color=(73, 109, 137))
    d = ImageDraw.Draw(img)
    d.text((10,10), "Default Profile", fill=(255,255,0))
    img.save('media/default.jpg')
    print("Default image created.")

if __name__ == '__main__':
    create_default_image()
