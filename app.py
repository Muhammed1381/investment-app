
import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="نموذج أبو حسين الاستثماري",
    page_icon="📊",
    layout="wide"
)

# تنسيق الواجهة
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Cairo:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Cairo', sans-serif;
}

.stApp {
    background: #F4F7FC;
    direction: rtl;
}

.block-container {
    padding-top: 2rem;
    max-width: 1450px;
}

h1, h2, h3, p {
    text-align: center;
}

.hero {
    background: linear-gradient(120deg, #142B52, #2463A6, #258C9C);
    padding: 35px 20px;
    border-radius: 22px;
    color: white;
    text-align: center;
    margin-bottom: 25px;
    box-shadow: 0 8px 25px #18365A22;
}

.hero h1 {
    color: white;
    font-size: 32px;
    font-weight: 800;
}

.hero p {
    color: #E1ECF8;
    font-size: 15px;
}

.metric-card {
    background: white;
    padding: 22px 12px;
    border-radius: 18px;
    text-align: center;
    border: 1px solid #E5EAF2;
    box-shadow: 0 4px 15px #18365A0D;
    min-height: 125px;
}

.metric-icon {
    font-size: 27px;
}

.metric-label {
    color: #68778D;
    font-size: 14px;
    margin-top: 7px;
}

.metric-value {
    color: #18365A;
    font-size: 25px;
    font-weight: 800;
}

.company-card {
    background: white;
    border: 1px solid #E5EAF2;
    border-radius: 17px;
    padding: 20px 12px;
    text-align: center;
    box-shadow: 0 4px 14px #18365A0A;
    margin-bottom: 12px;
}

.company-name {
    color: #18365A;
    font-size: 20px;
    font-weight: 800;
}

.company-number {
    color: #68778D;
    font-size: 13px;
}

.positive {
    color: #15966B;
    font-weight: 800;
}

.negative {
    color: #D94B55;
    font-weight: 800;
}

.section-title {
    color: #18365A;
    font-size: 23px;
    font-weight: 800;
    text-align: center;
    margin: 25px 0 18px 0;
}

div[data-testid="stMetric"] {
    background: white;
    padding: 15px;
    border-radius: 15px;
    border: 1px solid #E5EAF2;
}

.stButton button, .stFormSubmitButton button {
    border-radius: 10px;
    font-weight: 700;
}

[data-testid="stSidebar"] {
    background: #111827;
    border-left: 1px solid #263449;
}

[data-testid="stSidebar"] * {
    color: #FFFFFF !important;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label {
    color: #FFFFFF !important;
}

[data-testid="stSidebar"] [aria-checked="true"] {
    background-color: #2563EB !important;
    border-radius: 10px;
}

/* ألوان التحليل المالي */
[data-testid="stMetricLabel"],
[data-testid="stMetricValue"],
[data-testid="stMetricDelta"],
[data-testid="stMetric"] * {
    color: #000000 !important;
}

/* ألوان حقول إضافة الشركات */
[data-testid="stTextInput"] label,
[data-testid="stNumberInput"] label,
[data-testid="stTextInput"] input,
[data-testid="stNumberInput"] input,
[data-testid="stForm"] label {
    color: #000000 !important;
}

[data-testid="stTextInput"] input,
[data-testid="stNumberInput"] input {
    background-color: #FFFFFF !important;
}

</style>
""", unsafe_allow_html=True)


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


# القائمة الجانبية
st.sidebar.markdown("# 📊")
st.sidebar.title("أبو حسين الاستثماري")
st.sidebar.caption("نظام الاستخبارات الاستثمارية")

page = st.sidebar.radio(
    "القائمة الرئيسية",
    ["🏠 الرئيسية", "🏢 الشركات", "📈 التحليل المالي", "➕ إضافة شركة"]
)

st.sidebar.divider()
st.sidebar.info("نسخة تجريبية – بيانات افتراضية")


# حساب المؤشرات
total_revenue = sum(c["revenue"] for c in companies.values())
total_profit = sum(c["profit"] for c in companies.values())

average_margin = (
    total_profit / total_revenue * 100
    if total_revenue else 0
)


# رأس الصفحة
st.markdown("""
<div class="hero">
    <h1>📊 نموذج أبو حسين الاستثماري</h1>
    <p>منصة ذكية لمراقبة الشركات وتحليل الأداء واكتشاف الفرص الاستثمارية</p>
</div>
""", unsafe_allow_html=True)


# الصفحة الرئيسية
if page == "🏠 الرئيسية":

    st.markdown(
        '<div class="section-title">✨ ملخص الأداء المالي</div>',
        unsafe_allow_html=True
    )

    a, b, c, d = st.columns(4)

    metrics = [
        (a, "🏢", "عدد الشركات", f"{len(companies)}"),
        (b, "💰", "إجمالي الإيرادات", f"{total_revenue:,.0f}"),
        (c, "📈", "إجمالي الأرباح", f"{total_profit:,.0f}"),
        (d, "🎯", "متوسط هامش الربح", f"{average_margin:.1f}%")
    ]

    for col, icon, label, value in metrics:
        with col:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-icon">{icon}</div>
                <div class="metric-label">{label}</div>
                <div class="metric-value">{value}</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown(
        '<div class="section-title">🏆 الشركات ضمن النظام</div>',
        unsafe_allow_html=True
    )

    cols = st.columns(3)

    for i, (name, data) in enumerate(companies.items()):

        growth = (
            (data["revenue"] - data["old_revenue"])
            / data["old_revenue"] * 100
            if data["old_revenue"] else 0
        )

        growth_class = "positive" if growth >= 0 else "negative"
        icon = "🟢" if growth >= 0 else "🔴"

        with cols[i % 3]:
            st.markdown(f"""
            <div class="company-card">
                <div style="font-size:28px;">🏛️</div>
                <div class="company-name">{name}</div>
                <div class="company-number">
                    الإيرادات: {data['revenue']:,.0f} مليون
                </div>
                <div class="{growth_class}">
                    {icon} نمو الإيرادات: {growth:.2f}%
                </div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown(
        '<div class="section-title">📊 مقارنة الإيرادات</div>',
        unsafe_allow_html=True
    )

    chart_data = pd.DataFrame({
        "الشركة": list(companies.keys()),
        "الإيرادات": [c["revenue"] for c in companies.values()],
        "الأرباح": [c["profit"] for c in companies.values()]
    }).set_index("الشركة")

st.bar_chart(
    chart_data,
    horizontal=False,
    x_label="الشركات",
    y_label="القيمة بالمليون"
)


# صفحة الشركات
elif page == "🏢 الشركات":

    st.markdown(
        '<div class="section-title">🏢 دليل الشركات</div>',
        unsafe_allow_html=True
    )

    rows = []

    for name, data in companies.items():

        margin = (
            data["profit"] / data["revenue"] * 100
            if data["revenue"] else 0
        )

        growth = (
            (data["revenue"] - data["old_revenue"])
            / data["old_revenue"] * 100
            if data["old_revenue"] else 0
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


# صفحة التحليل المالي
elif page == "📈 التحليل المالي":

    st.markdown(
        '<div class="section-title">🔍 التحليل المالي للشركات</div>',
        unsafe_allow_html=True
    )

    if companies:

        selected = st.selectbox(
            "اختر الشركة",
            list(companies.keys())
        )

        data = companies[selected]

        margin = (
            data["profit"] / data["revenue"] * 100
            if data["revenue"] else 0
        )

        growth = (
            (data["revenue"] - data["old_revenue"])
            / data["old_revenue"] * 100
            if data["old_revenue"] else 0
        )

        a, b, c = st.columns(3)

        a.metric("💰 الإيرادات", f"{data['revenue']:,.0f} مليون")
        b.metric("💵 صافي الربح", f"{data['profit']:,.0f} مليون")
        c.metric("🎯 هامش الربح", f"{margin:.2f}%")

        st.metric("📈 نمو الإيرادات", f"{growth:.2f}%")

        chart = pd.DataFrame({
            "الفترة السابقة": [data["old_revenue"]],
            "الفترة الحالية": [data["revenue"]]
        }, index=["الإيرادات"])

        st.markdown("### مقارنة الفترتين")
        st.bar_chart(chart.T)


# صفحة إضافة شركة
elif page == "➕ إضافة شركة":

    st.markdown(
        '<div class="section-title">➕ إضافة شركة جديدة</div>',
        unsafe_allow_html=True
    )

    with st.form("add_company"):

        name = st.text_input("اسم الشركة")

        revenue = st.number_input(
            "الإيرادات بالمليون",
            min_value=0
        )

        profit = st.number_input(
            "صافي الربح بالمليون",
            min_value=0
        )

        old_revenue = st.number_input(
            "إيرادات الفترة السابقة بالمليون",
            min_value=0
        )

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

                st.success("تمت إضافة الشركة بنجاح")
                st.rerun()


# تذييل الصفحة
st.divider()

st.markdown(
    '<p style="color: black; text-align: center;">© نموذج أبو حسين الاستثماري | إصدار تجريبي</p>',
    unsafe_allow_html=True
)
