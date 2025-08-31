import os
from fpdf import FPDF
from datetime import datetime

def generate_pdf(result, suggestion, parent_name="Parent", child_name="Child", confidence=0):
    pdf = FPDF()
    pdf.add_page()

    # ✅ Center watermark image
    base_dir = os.path.dirname(os.path.abspath(__file__))
    img_path = os.path.join(base_dir, "..", "static", "img", "pdf_bg.png")


    print("[Using image]:", img_path)
    print("Exists?", os.path.exists(img_path))  

    if os.path.exists(img_path):
        # Get center position for A4 (210 x 297 mm at 72dpi ≈ 595 x 842 pt)
        x = (210 - 100) / 2  # adjust width if needed
        y = (297 - 100) / 2  # adjust height if needed
        pdf.image(img_path, x=x, y=y, w=100, h=100)
    else:
        print("Watermark image not found!")

    # Content
    pdf.set_font("Arial", 'B', 18)
    pdf.set_text_color(0, 102, 204)
    pdf.cell(200, 10, "Autism Screening Report", ln=True, align="C")

    pdf.set_text_color(0, 0, 0)
    pdf.set_font("Arial", '', 11)
    pdf.cell(200, 10, f"Date: {datetime.today().strftime('%B %d, %Y')}", ln=True, align="C")
    pdf.ln(10)

    pdf.set_font("Arial", 'B', 12)
    pdf.cell(200, 10, f"Parent Name: {parent_name}", ln=True)
    pdf.cell(200, 10, f"Child Name: {child_name}", ln=True)
    pdf.ln(10)

    pdf.set_font("Arial", 'B', 12)
    pdf.cell(200, 10, f"Prediction Result: {result}", ln=True)

    pdf.set_font("Arial", '', 12)
    pdf.cell(200, 10, f"Model Confidence: {confidence}%", ln=True)
    pdf.ln(10)

    pdf.set_font("Arial", 'I', 12)
    pdf.multi_cell(0, 10, f"Suggestion:\n{suggestion}")

    file_path = "autism_report.pdf"
    pdf.output(file_path)
    return file_path
