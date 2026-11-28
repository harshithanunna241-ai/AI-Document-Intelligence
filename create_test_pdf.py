from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

file_path = "documents/second_test_document.pdf"

c = canvas.Canvas(file_path, pagesize=letter)

c.drawString(100, 750, "Renewable Energy")
c.drawString(100, 720, "Renewable energy comes from natural sources.")
c.drawString(100, 690, "Solar energy uses sunlight to generate electricity.")
c.drawString(100, 660, "Wind energy uses wind turbines to produce electricity.")
c.drawString(100, 630, "Hydropower uses flowing water to generate electricity.")

c.save()

print("Second test PDF created successfully.")