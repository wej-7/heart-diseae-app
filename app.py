import streamlit as st
import pandas as pd
import joblib
import numpy as np

model = joblib.load('heart_disease_model.pkl')

st.set_page_config(page_title="نظام التنبؤ بأمراض القلب", page_icon="❤️", layout="centered")
st.title("❤️ نظام المساعد الذكي للتنبؤ بأمراض القلب")

col1, col2 = st.columns(2)

with col1:
    age = st.number_input("العمر", min_value=1, max_value=120, value=50)
    sex = st.selectbox("الجنس", options=[("ذكر", 1), ("أنثى", 0)], format_func=lambda x: x[0])[1]
    cp = st.selectbox("نوع ألم الصدر", options=[("نموذجي", 0), ("غير نموذجي", 1), ("آلام غير ذبحة", 2), ("بدون أعراض", 3)], format_func=lambda x: x[0])[1]
    trestbps = st.number_input("ضغط الدم الانقباضي", min_value=50, max_value=250, value=120)
    chol = st.number_input("مستوى الكوليسترول", min_value=100, max_value=600, value=200)
    fbs = st.selectbox("نسبة السكر في الدم صائم > 120", options=[("نعم", 1), ("لا", 0)], format_func=lambda x: x[0])[1]

with col2:
    restecg = st.selectbox("تخطيط القلب الكهربائي", options=[("طبيعي", 0), ("شذوذ", 1), ("تضخم محتمل", 2)], format_func=lambda x: x[0])[1]
    thalach = st.number_input("أقصى معدل لضربات القلب", min_value=60, max_value=220, value=150)
    exang = st.selectbox("ذبحة صدرية ناتجة عن التمارين", options=[("نعم", 1), ("لا", 0)], format_func=lambda x: x[0])[1]
    oldpeak = st.number_input("انخفاض موجة ST", min_value=0.0, max_value=10.0, value=1.0, step=0.1)
    slope = st.selectbox("ميل مقطع ST", options=[("صاعد", 0), ("مستوٍ", 1), ("هابط", 2)], format_func=lambda x: x[0])[1]
    ca = st.selectbox("عدد الأوعية الدموية الرئيسية", options=[0, 1, 2, 3, 4], index=0)
    thal = st.selectbox("فحص الثلاسيميا", options=[("طبيعي", 1), ("عيب ثابت", 2), ("عيب قابل للشفاء", 3)], format_func=lambda x: x[0])[1]

if st.button("🔍 تحليل المؤشرات الحيوية"):
    input_data = np.array([[age, sex, cp, trestbps, chol, fbs, restecg, thalach, exang, oldpeak, slope, ca, thal]])
    prediction = model.predict(input_data)[0]
    
    st.subheader("📊 نتيجة التحليل:")
    if prediction == 1:
        st.error("🚨 تنبيه: المؤشرات تشير إلى احتمالية وجود إصابة.")
    else:
        st.success("✅ النتيجة سليمة: المؤشرات تشير إلى عدم وجود إصابة.")