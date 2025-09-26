import streamlit as st
from reportlab.lib.pagesizes import A4, landscape
from reportlab.pdfgen import canvas
from reportlab.lib.units import inch
import os
import datetime

# Blockchain logic
class CertificateBlockchain:
    def __init__(self):
        self.chain = []

    def add_certificate(self, name, uid, event):
        cert_data = {
            "name": name,
            "uid": uid,
            "event": event,
            "timestamp": str(datetime.datetime.now())
        }
        self.chain.append(cert_data)

    def verify_certificate(self, name, uid):
        for cert in self.chain:
            if cert["name"].lower() == name.lower() and cert["uid"] == uid:
                return True, cert
        return False, None


blockchain = CertificateBlockchain()

# Function to generate certificate PDF
def generate_certificate(name, uid, event):
    file_name = f"certificate_{uid}.pdf"
    c = canvas.Canvas(file_name, pagesize=landscape(A4))
    width, height = landscape(A4)

    # Border
    c.setLineWidth(4)
    c.rect(30, 30, width-60, height-60)

    # University logo (top-center)
    logo_path = "logo.png"  # <-- yaha tum apna logo file naam rakho
    if os.path.exists(logo_path):
        c.drawImage(logo_path, width/2 - 60, height-140, width=120, height=120, preserveAspectRatio=True, mask='auto')

    # Title
    c.setFont("Helvetica-Bold", 28)
    c.drawCentredString(width/2, height-180, "Certificate of Participation")

    # Main content
    c.setFont("Helvetica", 14)
    text = c.beginText(80, height-250)
    text.setFont("Helvetica", 14)
    content = f"""
This is to proudly certify that

{name}

has been awarded this certificate in recognition of his/her valuable presence 
and wholehearted participation in {event}, organized by Chandigarh University.

During the course of this program, he/she has exhibited remarkable enthusiasm, sincerity, 
and dedication. His/Her willingness to learn, active involvement, and positive attitude 
have contributed significantly to the success of the event.

This certificate is a testimony of his/her genuine efforts and constructive engagement, 
which have left a lasting impression. We truly appreciate the commitment, discipline, 
and energy demonstrated throughout the activity.

We extend our warmest congratulations and best wishes for his/her continued personal, 
academic, and professional growth, and hope that this achievement will inspire further 
accomplishments in the future.
"""
    for line in content.split("\n"):
        text.textLine(line.strip())
    c.drawText(text)

    # HOD and Deputy HOD
    c.setFont("Helvetica-Bold", 12)
    c.drawString(100, 100, "Dr. Vipin Sharma")
    c.setFont("Helvetica", 10)
    c.drawString(100, 85, "HOD")

    c.setFont("Helvetica-Bold", 12)
    c.drawRightString(width-100, 100, "Dr. Divya Dang")
    c.setFont("Helvetica", 10)
    c.drawRightString(width-100, 85, "Deputy HOD")

    c.save()
    return file_name


# Streamlit UI
st.title("🎓 Certificate Blockchain App")

menu = ["Add Certificate", "Verify Certificate", "Blockchain Viewer"]
choice = st.sidebar.selectbox("Menu", menu)

if choice == "Add Certificate":
    st.subheader("Add New Certificate")
    name = st.text_input("Student Name")
    uid = st.text_input("Student UID (Mandatory)")
    event = st.text_input("Event Name")
    if st.button("Generate & Add"):
        if name and uid and event:
            blockchain.add_certificate(name, uid, event)
            cert_file = generate_certificate(name, uid, event)
            with open(cert_file, "rb") as f:
                st.download_button("Download Certificate", f, file_name=cert_file)
            st.success("✅ Certificate added to blockchain!")
        else:
            st.error("Name, UID and Event are mandatory!")

elif choice == "Verify Certificate":
    st.subheader("Verify Certificate")
    name = st.text_input("Enter Student Name")
    uid = st.text_input("Enter UID")
    if st.button("Verify"):
        valid, cert = blockchain.verify_certificate(name, uid)
        if valid:
            st.success(f"✅ Certificate found for {cert['name']} (UID: {cert['uid']})")
            st.info(f"Event: {cert['event']}")
        else:
            st.error("❌ Certificate not found!")

elif choice == "Blockchain Viewer":
    st.subheader("Blockchain Ledger")
    if blockchain.chain:
        for i, cert in enumerate(blockchain.chain):
            st.write(f"Block {i+1}: {cert}")
    else:
        st.warning("Blockchain is empty.")
