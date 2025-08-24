import streamlit as st
import math

# إعدادات الصفحة
st.set_page_config(page_title="Echo Heating Calculation", page_icon="🔥", layout="centered")

# اللوجو
st.image("logo.jpeg", width=150)
st.title("Echo Heating Calculation")
st.write("صفحة الحسابات الرسمية لشركة **Echo Heating** 🔥")

# ---------------- Radiator Section ----------------
st.header("حساب التدفئة بالردياتير")
area_radiator = st.number_input("أدخل مساحة الغرفة (م²):", min_value=0.0, step=1.0)

if st.button("احسب عدد الشرائح"):
    if area_radiator > 0:
        required_power = area_radiator * 100   # 100 واط لكل متر
        slices = math.ceil(required_power / 165)  # كل شريحة 165 واط
        st.success(f"🔹 القدرة المطلوبة: {required_power} واط \n\n 🔹 عدد الشرائح: {slices} شريحة")
    else:
        st.error("من فضلك أدخل مساحة صحيحة")

# ---------------- Underfloor Section ----------------
st.header("حساب التدفئة الأرضية")
area_underfloor = st.number_input("أدخل مساحة الغرفة (م²) للتدفئة الأرضية:", min_value=0.0, step=1.0)

if st.button("احسب المواسير والزونات"):
    if area_underfloor > 0:
        pipe_length = area_underfloor * 5   # 5 متر ماسورة لكل م²
        zones = math.ceil(area_underfloor / 100)  # كل زون 100 م²
        st.success(f"🔹 عدد أمتار المواسير: {pipe_length} متر \n\n 🔹 عدد الزونات: {zones}")
    else:
        st.error("من فضلك أدخل مساحة صحيحة")
