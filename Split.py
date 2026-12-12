from argparse import ArgumentParser
from pypdf import PdfReader, PdfWriter
from pdf2image import convert_from_path
from pyzbar.pyzbar import decode, ZBarSymbol

parser = ArgumentParser(
          prog='python3 ./splitpdf.py',
          description='Split PDF on multiple files with barcodes delimiter',
          epilog='please donate :)')

parser.add_argument('filename')
args = parser.parse_args()

writer = PdfWriter()
sourcePDF = args.filename

images = convert_from_path(sourcePDF)
decodedList = []
barcodePages = []
barcodes = []

for i in range(len(images)):
        if decode(images[i]) != []:
                barcodePages.append(i)
                barcodes.append(decode(images[i]))

for bPage in range(len(barcodePages)-1):
        filename=\
barcodes[bPage][0].data.decode\
("utf-8",errors="ignore")\
+ '.pdf'
        startPage = barcodePages[bPage]
        endPage = barcodePages[bPage+1]-1
        print(f'Creating separate document for pages {startPage} - {endPage}, document name: {filename}')
        writer.append(sourcePDF, (startPage, endPage))
        writer.write(filename)
 
