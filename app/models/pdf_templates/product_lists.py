from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from typing import List
import base64

class Product:
    def __init__(self, name: str, price: float, description: str = ""):
        self.name = name
        self.price = price
        self.description = description

def generate_product_list_pdf(products: List[Product], filename: str = "product_list.pdf"):
    """
    Generate a PDF listing up to 10 products using reportlab.
    :param products: List of Product objects (max 10)
    :param filename: Output PDF filename
    """
    if len(products) > 10:
        raise ValueError("A maximum of 10 products can be listed.")

    c = canvas.Canvas(filename, pagesize=letter)
    width, height = letter
    y = height - 50

    c.setFont("Helvetica-Bold", 18)
    c.drawString(50, y, "Product List")
    y -= 40

    c.setFont("Helvetica-Bold", 12)
    c.drawString(50, y, "Name")
    c.drawString(250, y, "Price")
    c.drawString(350, y, "Description")
    y -= 20
    c.setFont("Helvetica", 12)

    for product in products:
        c.drawString(50, y, product.name)
        c.drawString(250, y, f"${product.price:.2f}")
        c.drawString(350, y, product.description[:40])
        y -= 20
        if y < 50:
            c.showPage()
            y = height - 50
            c.setFont("Helvetica", 12)

    c.save()

if __name__ == "__main__":
    products = [
        Product("laptop", 200.99, "Description 1"),
        Product("smartphone", 299.99, "Description 2"),
        Product("tablet", 399.99, "Description 3"),
        Product("headphones", 499.99, "Description 4"),
        Product("smartwatch", 599.99, "Description 5"),
        Product("camera", 699.99, "Description 6"),
        Product("stationaries", 79.99, "Description 7"),
        Product("backpack", 89.99, "Description 8"),
        Product("tent", 19.99, "Description 9"),
        Product("blankets", 109.99, "Description 10"),
    ]
    generate_product_list_pdf(products, "my_product_list.pdf")
    print("PDF generated: my_product_list.pdf")

    

with open("my_product_list.pdf", "rb") as f:
    encoded_pdf = base64.b64encode(f.read()).decode("utf-8")

doc = {
    "filename": "my_product_list.pdf",
    "data": encoded_pdf
}
