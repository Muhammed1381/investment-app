import streamlit as st

st.title("لوحة الاستخبارات الاستثمارية")

st.subheader("تحليل إيرادات الشركات")

revenues = {
    "العثيم": 2500,
    "جرير": 1200,
    "المراعي": 5000,
    "STC": 18000,
    "سابك": 8000
}

for company, revenue in revenues.items():
    st.write(company, revenue)

total = sum(revenues.values())
