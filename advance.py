import streamlit as st
import qrcode
from PIL import Image
import io
import uuid

st.title("🚇 Metro → 🚕 Cab Handoff (Simple Flow)")

# Step 1: Origin & Destination
stations = ["Miyapur", "JNTU College", "KPHB Colony", "Kukatpally",
            "Ameerpet", "Begumpet", "Paradise", "MG Bus Station", "Dilsukhnagar"]

origin = st.selectbox("Select origin station", stations)
destination = st.selectbox("Select destination station", stations)
if st.button("book ticket"):
    st.error("enter details of journey")
elif origin==destination:
    st.error("source and destination cant be same")
else:
    booking_id=str(uuid.uuid4())[:8]
    if origin and destination:
        st.success(f"Metro booked from {origin} to {destination}")

        # Step 3: Cab selection only after valid metro booking
        cab = st.radio("Select a cab", ["car - ₹150", "bike - ₹120", "Auto - ₹80"])

        if cab:
            st.success(f"You selected: {cab}")

            # Step 4: Payment QR
            if st.button("Generate QR for Payment"):
                payload = f"PAYMENT for {cab} from {origin} to {destination}"
                qr = qrcode.make(payload)
                buf = io.BytesIO()
                qr.save(buf, format="PNG")
                st.image(Image.open(buf), caption="Scan to Pay")
