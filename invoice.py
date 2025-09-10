from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

def create_invoice(customer, amount, invoice_no):
    file_name = f"Invoice_{invoice_no}.pdf"
    c = canvas.Canvas(file_name, pagesize=A4)

    c.drawString(100, 800, f"Invoice No: {invoice_no}")
    c.drawString(100, 780, f"Customer: {customer}")
    c.drawString(100, 760, f"Amount Due: ${amount}")

    c.save()
    print(f"Invoice saved as {file_name}")

create_invoice("ABC Corp", 1500, 101)
