import sys
import pytesseract as tess
from tkinter import filedialog

tess.pytesseract.tesseract_cmd = (r'C:\Users\ST PC\PycharmProjects\pythonProject\venv'
                                  r'\Lib\site-packages\Tesseract-OCR\tesseract.exe')

file_path = filedialog.askopenfilename(filetypes=[("Image files", "*.jpg *.jpeg *.png *.bmp *.tiff")])
if file_path:
    text = tess.image_to_string(file_path)
    if not text:
        print("Image contains no text")
        sys.exit()
    print()
    print(text)
else:
    print("Image not found.")
