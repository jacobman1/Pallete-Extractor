from PIL import Image
import sys

def extract_palette(image_path, n=6):
    img = Image.open(image_path).convert("RGB").resize((150, 150))
    quantized = img.quantize(colors=n, kmeans=n)
    palette_data = quantized.getpalette()[:n * 3]
    colors = [tuple(palette_data[i:i+3]) for i in range(0, len(palette_data), 3)]
    return [f"#{r:02x}{g:02x}{b:02x}" for r, g, b in colors]

if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else input("Image path: ")
    for color in extract_palette(path):
        print(color)
