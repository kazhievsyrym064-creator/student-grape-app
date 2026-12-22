import streamlit as st

st.set_page_config(
    page_title="Student Dashboard",
    page_icon="🎓",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #10182b, #25234e);
    color: white;
}
h1, h2, h3, p, label {
    color: white !important;
}
.stButton > button {
    background: linear-gradient(90deg, #6366f1, #9333ea);
    color: white;
    border: none;
    border-radius: 15px;
    padding: 15px;
    width: 100%;
    font-size: 18px;
}
.stButton > button:hover {
    color: white;
    background: #7c3aed;
}
[data-testid="stMetricValue"] {
    color: #a5b4fc;
}
</style>
""", unsafe_allow_html=True)

st.title("🎓 Student Dashboard 2.0")
st.write("Біліміңді бағала, болашағыңды қалыптастыр!")
st.divider()

name = st.text_input("👤 Cтуденттер аты-жөні")

col1, col2, col3 = st.columns(3)

with col1:
    math = st.slider("📐 Математика", 0, 100, 50)

with col2:
    python = st.slider("🐍 Python", 0, 100, 50)

with col3:
    web = st.slider("🌐 Web", 0, 100, 50)

if st.button("🚀 Нәтижені есептеу"):
    if not name.strip():
        st.warning("Аты-жөніңізді енгізіңіз!")
    else:
        average = (math + python + web) / 3

        st.divider()
        st.subheader(f"👤 Студент: {name}")
        st.metric("Орташа балл", f"{average:.2f}")
        st.progress(average / 100)

        if average >= 85:
            st.success("🏆 Өте жақсы нәтиже!")
            st.balloons()
        elif average >= 70:
            st.info("👏 Жақсы нәтиже!")
        elif average >= 50:
            st.warning("Қанағаттанарлық нәтиже")
        else:
            st.error("Үлгерімді жақсарту қажет")

        st.subheader("📊 Пәндер бойынша көрсеткіш")
        st.bar_chart({
            "Математика": math,
            "Python": python,
            "Web": web
        })

st.divider()
st.caption("© 2026 | SYRYM STUDENT SYSTEM")