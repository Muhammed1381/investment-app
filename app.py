import streamlit as st

st.title("نموذج أبو حسين الاستثماري")

if "revenues" not in st.session_state:
    st.session_state.revenues = {
        "العثيم": 2500,
        "جرير": 1200,
        "المراعي": 5000,
        "STC": 18000,
        "سابك": 8000
    }

st.subheader("إضافة شركة")

company = st.text_input("اسم الشركة")
revenue = st.number_input("الإيرادات بالمليون", min_value=0)

if st.button("إضافة الشركة"):
    if company.strip():
        if company in st.session_state.revenues:
            st.warning("هذه الشركة موجودة مسبقاً")
        else:
            st.session_state.revenues[company] = revenue
            st.success("تمت إضافة الشركة بنجاح")
    else:
        st.warning("اكتب اسم الشركة أولاً")
st.subheader("تعديل إيرادات شركة")

company_to_edit = st.selectbox(
    "اختر الشركة للتعديل",
    list(st.session_state.revenues.keys()),
    key="edit_company"
)

new_revenue = st.number_input(
    "الإيرادات الجديدة بالمليون",
    min_value=0,
    value=st.session_state.revenues[company_to_edit],
    key="new_revenue"
)

if st.button("حفظ التعديل"):
    st.session_state.revenues[company_to_edit] = new_revenue
    st.success("تم تحديث الإيرادات")
    st.rerun()
    
st.subheader("الشركات")
company_to_delete = st.selectbox(
    "اختر شركة لحذفها",
    list(st.session_state.revenues.keys())
)

if st.button("حذف الشركة"):
    del st.session_state.revenues[company_to_delete]
    st.success("تم حذف الشركة")
    st.rerun()
for name, value in st.session_state.revenues.items():
    st.write(name, value)

st.metric(
    "إجمالي الإيرادات",
    sum(st.session_state.revenues.values())
)
