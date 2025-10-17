# pip install reportlab

from reportlab.pdfgen import canvas


# crear el pdf 

pdf = canvas.Canvas("mi_archivo.pdf")

# agregar texto 
pdf.drawString(100, 750, "hola, este es mi primer pdf")

#guardar archivo 
pdf.save()

