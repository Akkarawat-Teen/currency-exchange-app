# app.py
import streamlit as st
import requests

st.set_page_config(page_title="💱 โปรแกรมแสดงการแลกเปลี่ยนเงินตรา", page_icon="💰")

st.title("💱 โปรแกรมแสดงการแลกเปลี่ยนเงินตรา")
st.write("แปลงค่าเงินแบบเรียลไทม์ด้วยอัตราแลกเปลี่ยนจาก API")

# ส่วนเลือกสกุลเงิน
base_currency = st.selectbox("เลือกสกุลเงินต้นทาง", ["USD", "THB", "EUR", "JPY", "GBP"])
target_currency = st.selectbox("เลือกสกุลเงินปลายทาง", ["THB", "USD", "EUR", "JPY", "GBP"])
amount = st.number_input("จำนวนเงิน", min_value=0.0, value=1.0, step=1.0)

# ปุ่มแปลงค่าเงิน
if st.button("แปลงค่าเงิน 💵"):
    url = f"https://api.exchangerate-api.com/v4/latest/{base_currency}"
    response = requests.get(url)
    
    if response.status_code == 200:
        data = response.json()
        rate = data["rates"][target_currency]
        result = amount * rate
        st.success(f"{amount:,.2f} {base_currency} = {result:,.2f} {target_currency}")
    else:
        st.error("ไม่สามารถดึงข้อมูลอัตราแลกเปลี่ยนได้")

st.caption("ข้อมูลจาก https://www.exchangerate-api.com")
