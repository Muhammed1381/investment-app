import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="نموذج أبو حسين الاستثماري",
    layout="wide"
)

st.title("نموذج أبو حسين الاستثماري")
st.caption("نظام تجريبي للاستخبارات والتحليل الاستثماري")

# البيانات التجريبية
if "companies" not in st.session_state:
    st.session_state.companies = {
        "العثيم": {"revenue": 2500, "profit": 180, "old_revenue": 2200},
        "جرير": {"revenue": 1200, "profit": 150, "old_revenue": 1100},
        "المراعي": {"revenue": 5000, "profit": 600, "old_revenue": 4700},
        "STC": {"revenue": 18000, "profit": 2500, "old_revenue": 17000},
        "سابك": {"revenue": 8000, "profit": 400, "old_revenue": 8500}
    }

companies = st.session_state.companies

# المؤشرات العامة
total_revenue = sum(c["revenue"] for c in companies.values())
total_profit = sum(c["profit"] for c in companies.values())

st.subheader("المؤشرات الرئيسية")

col1, col2, col3 = st.columns(3)

col1.metric("عدد الشركات", len(companies))
col2.metric("إجمالي الإيرادات", f"{total_revenue:,.0f} مليون")
col3.metric("إجمالي الأرباح", f"{total_profit:,.0f} مليون")

st.divider()

# جدول الشركات
st.subheader("التحليل المالي للشركات")

rows = []

for name, data in companies.items():
    margin = data["profit"] / data["revenue"] * 100
    growth = (
        (data["revenue"] - data["old_revenue"])
        / data["old_revenue"] * 100
    )

    rows.append({
        "الشركة": name,
        "الإيرادات": data["revenue"],
        "صافي الربح": data["profit"],
        "هامش الربح %": round(margin, 2),
        "نمو الإيرادات %": round(growth, 2)
    })

st.dataframe(
    pd.DataFrame(rows),
    use_container_width=True,
    hide_index=True
)

st.divider()

# تحليل شركة
st.subheader("تحليل شركة")

selected = st.selectbox(
    "اختر الشركة",
    list(companies.keys())
)

data = companies[selected]

margin = data["profit"] / data["revenue"] * 100
growth = (
    (data["revenue"] - data["old_revenue"])
    / data["old_revenue"] * 100
)

a, b, c = st.columns(3)

a.metric("الإيرادات", f"{data['revenue']:,} مليون")
b.metric("صافي الربح", f"{data['profit']:,} مليون")
c.metric("هامش الربح", f"{margin:.2f}%")

st.metric("نمو الإيرادات", f"{growth:.2f}%")

st.bar_chart({
    "الإيرادات": {
        "الفترة السابقة": data["old_revenue"],
        "الفترة الحالية": data["revenue"]
    }
})

st.divider()

# إضافة شركة
st.subheader("إضافة شركة")

with st.form("add_company"):
    name = st.text_input("اسم الشركة")
    revenue = st.number_input("الإيرادات بالمليون", min_value=0)
    profit = st.number_input("صافي الربح بالمليون", min_value=0)
    old_revenue = st.number_input("إيرادات الفترة السابقة بالمليون", min_value=0)

    submitted = st.form_submit_button("إضافة الشركة")

    if submitted:
        if not name.strip():
            st.warning("اكتب اسم الشركة")
        elif name in companies:
            st.warning("الشركة موجودة مسبقاً")
        elif revenue <= 0 or old_revenue <= 0:
            st.warning("يجب إدخال إيرادات أكبر من صفر")
        elif profit > revenue:
            st.warning("صافي الربح لا يمكن أن يتجاوز الإيرادات")
        else:
            companies[name] = {
                "revenue": revenue,
                "profit": profit,
                "old_revenue": old_revenue
            }
            st.success("تمت إضافة الشركة")
            st.rerun()

st.caption("ملاحظة: جميع الأرقام الحالية تجريبية وليست بيانات مالية فعلية.")
