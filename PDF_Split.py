from pypdf import PdfReader, PdfWriter
from pdf2image import convert_from_path
from pyzbar.pyzbar import decode
from pathlib import Path
import re

#Описуємо функції для роботи

#Отримання інформації відносно баркоду на сторінці 
#def get_barcode(pdf_path: str, page_number_1base: int, dpi: int = 250) -> str | None:
#    images = convert_from_path(pdf_path, dpi=dpi, first_page=page_number_1base,
#                               last_page=page_number_1base)
#    img = images[0]
#    barcode = decode(img)
#    for b in barcode:
#        print("Barcode found")
#        data = b.data.decode("utf-8",errors="ignore")
#        print(f"RAW barcode - {data}" )
#        m = re.search(r"\d+",data)
#        if m:
#            return m.group(0)
#    return None


pdf_path = r"C:\TEMP\CMD521\IN\2.pdf"
out_png = Path("C:\TEMP\CMD521\OUT")
output_pdf=Path("C:\TEMP\CMD521\OUT")
out_png.mkdir(parents=True,exist_ok=True)

reader = PdfReader(pdf_path)
num_pages = len(reader.pages)
print(f"Кількість сторінок у документі - {num_pages}")

metadata = reader.metadata
print("\nВластивості документа:")
for key, value in metadata.items():
    print(f"{key}: {value}")

#titel = metadata.get("/Name")
author = metadata.get("/Author")
#print(f"Назва: {titel}")
print(f"Автор: {author}")

current_br = None
writer = None

for i, page in enumerate(reader.pages, start=1):
    print(f"Сторінка {i}")
    images = convert_from_path(pdf_path, dpi=200, first_page=i, last_page=i)
    img = images[0]
    png_path = out_png / f"pages{i:04d}.png"
    img.save(png_path, "PNG")
    print(f"PNG created - ", png_path)
    barcode = decode(img)
    
    for b in barcode:
        data = b.data.decode("utf-8",errors="ignore")
        print(f"RAW barcode - {data}" )
        m = re.search(r"\d+",data)
        if data:
            barcode_number = data
            print(f"Barcode: {barcode_number}")
            break 
        
    if barcode_number:
        if writer is not None and current_br is not None:
            out_pdf = output_pdf / f"{current_br}.pdf"
            with open(out_pdf, "wb") as f:
                writer.write(f)
            print(f"PDF create: {out_pdf}")
        
        current_br = barcode_number
        writer = PdfWriter()
    if writer is not None:
        writer.add_page(page)

    if writer is not None and current_br is not None:
            out_pdf = output_pdf / f"{current_br}.pdf"
            with open(out_pdf, "wb") as f:
                writer.write(f)
            print(f"PDF create: {output_pdf}")
        
    current_br = barcode_number
    writer = PdfWriter()




