import streamlit as st

st.title("نموذج ابو حسين الاستثماري ")

st.subheader("إضافة شركة")

company = st.text_input("اسم الشركة")
revenue = st.number_input("الإيرادات بالمليون", min_value=0)

if st.button("إضافة الشركة"):
    st.success("تمت إضافة الشركة")

st.subheader("الشركات")

revenues = {
    "العثيم": 2500,
    "جرير": 1200,
    "المراعي": 5000,
    "STC": 18000,
    "سابك": 8000
}

for name, value in revenues.items():
    st.write(name, value)

st.metric("إجمالي الإيرادات", sum(revenues.values()))
