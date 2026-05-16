import streamlit as st
import base64

# =========================
# إعداد الصفحة
# =========================
st.set_page_config(page_title="تسجيل الدخول", layout="centered")

# =========================
# بيانات الدخول
# =========================
ADMIN_EMAIL = "azza"
ADMIN_PASSWORD = "maitha"



MANAGERS = {
    "mmaitha13@icloud.com": {
        "name": "صفية المحرزي",
        "password": "1111"
    },

    "kalm@gmail.com": {
        "name": "جلثم ال مندوس",
        "password": "2222"
    },

    "ahals@gmail.com": {
        "name": "أحمد السويدي",
        "password": "3333"
    },

    "hamazza@gmail.com": {
        "name": "حمد و عزه",
        "password": "4444"
    },


    "faralm@gmail.com": {
        "name": "فارس ال مندوس",
        "password": "5555"
    },

    "aanoaln@gmail.com": {
        "name": "عنود النعيمي",
        "password": "6666"
    }
}


# =========================
# تحميل الصور
# =========================
with open("assets/h.jpg", "rb") as f:
    bg = base64.b64encode(f.read()).decode()

with open("assets/logo.png", "rb") as f:
    logo = base64.b64encode(f.read()).decode()

# =========================
# التصميم الكامل
# =========================
st.markdown(f"""
<style>

@import url('https://fonts.googleapis.com/css2?family=Tajawal:wght@300;400;500;700&display=swap');

html, body, * {{
    font-family: 'Tajawal', sans-serif !important;
    direction: rtl;
}}

[data-testid="stSidebar"] {{
    display:none;
}}

header {{
    display:none;
}}

[data-testid="stAppViewContainer"] {{
    background: #f7f2ed;
    background-attachment: fixed;
}}

/* -----------------------------
   الصورة اليسار
------------------------------ */
.top-left {{
    position: fixed;
    top: 20px;
    left: 20px;
    z-index: 100;
}}

.top-left img {{
    width: 550px;
    border-radius: 12px;
}}

/* -----------------------------
   اللوقو فوق يمين
------------------------------ */
.top-right {{
    position: fixed;
    top: 25px;
    right: 45px;
    display: flex;
    align-items: center;
    gap: 12px;
    z-index: 999;
}}

.top-right img {{
    height: 70px;
}}

/* -----------------------------
   عنوان تسجيل الدخول
------------------------------ */
.login-title {{
    text-align: center;
    font-size: 30px;
    font-weight: 700;
    color: #4b3832;
    margin-bottom: 25px;
}}

/* -----------------------------
   Inputs
------------------------------ */
div[data-baseweb="input"] > div {{
    background-color: #fffaf6 !important;
    border-radius: 10px !important;
    border: 2px solid transparent !important;
    transition: all 0.25s ease-in-out !important;
}}

input[type="text"], 
input[type="password"] {{
    background-color: transparent !important;
    color: #4b3832 !important;
    font-size: 16px !important;
    text-align: right !important;
}}

input::placeholder {{
    color: #9a7b5d !important;
}}

div[data-baseweb="input"]:hover > div {{
    background-color: #f7ede3 !important;
    border-color: #6b3e09 !important;
    box-shadow: 0 0 8px rgba(107, 62, 9, 0.35) !important;
}}

div[data-baseweb="input"]:focus-within > div {{
    background-color: #f2e4d8 !important;
    border-color: #6b3e09 !important;
    box-shadow: 0 0 10px rgba(107, 62, 9, 0.4) !important;
}}

/* -----------------------------
   زر الدخول
------------------------------ */
div.stButton {{
    display:flex !important;
    justify-content:center !important;
}}

div.stButton > button {{

    width: 220px !important;
    height: 55px !important;

    background: #d8bfa3 !important;
    color: white !important;

    border: none !important;

    border-radius: 40px !important;

    font-weight: 600 !important;
    font-size: 20px !important;

    transition: .3s ease !important;

    display: block !important;
    margin: auto !important;

}}

div.stButton > button:hover {{
    background: #c9ab8b !important;
}}

/* -----------------------------
   بوكس تسجيل الدخول
------------------------------ */
.login-container {{
    width: 420px;
    margin: 150px auto 0;
}}

</style>
""", unsafe_allow_html=True)

# =========================
# الهيدر
# =========================
st.markdown(f"""
<div class="top-left">
    <img src="data:image/jpg;base64,{bg}">
</div>

<div class="top-right">
    <img src="data:image/png;base64,{logo}">
</div>
""", unsafe_allow_html=True)

# =========================
# واجهة تسجيل الدخول
# =========================
st.markdown("<div class='login-container'>", unsafe_allow_html=True)

st.markdown("<div class='login-title'>تسجيل الدخول</div>", unsafe_allow_html=True)

email = st.text_input("البريد الإلكتروني")
password = st.text_input("كلمة المرور", type="password")

# =========================
# زر الدخول
# =========================
if st.button("دخول"):

    # السكرتيرة
    if email == ADMIN_EMAIL and password == ADMIN_PASSWORD:
        st.session_state["role"] = "admin"
        st.switch_page("pages/dashboard_admin.py")

    # المدراء
    elif email in MANAGERS:

        if password == MANAGERS[email]["password"]:
            st.session_state["role"] = "manager"
            st.session_state["manager_name"] = MANAGERS[email]["name"]
            st.switch_page("pages/dashboard_manager.py")

        else:
            st.error("كلمة المرور غير صحيحة")

    else:
        st.error("الحساب غير موجود")

st.markdown("</div>", unsafe_allow_html=True)
