import streamlit as st
import base64
import streamlit.components.v1 as components


# ────────────────
# Page configuration
# ────────────────
st.set_page_config(
    page_title="المنصّة الذكية لمتابعة التكليفات",
    layout="wide",
page_icon="Wlogo.png",
    initial_sidebar_state="collapsed"
)

# --- URL Redirect Handler (Welcome Page) ---
params = st.query_params
if params.get("go") == "login":
    st.switch_page("pages/login_app.py")


st.markdown("""
<style>
[data-testid="stSidebar"] {display: none;}
/* Hide Streamlit default header & menu */
header[data-testid="stHeader"] {
    display: none !important;
}

div[data-testid="stToolbar"] {
    display: none !important;
}

</style>
""", unsafe_allow_html=True)
# ────────────────
# Load images
# ────────────────
def load_image_as_base64(image_file):
    with open(image_file, "rb") as f:
        return base64.b64encode(f.read()).decode()

images = [
    "d.png",   # الصفحة الأولى - المنصة الذكية
    "ai.png",  # التحليل الذكي
    "al.png",  # التنبيه الإداري
    "db.png",  # لوحة المعلومات
    "rc.png",  # التوصيات
    "cb.png"   # المساعد الذكي
]
encoded_images = [load_image_as_base64(img) for img in images]

# ────────────────
# Streamlit layout tweaks
# ────────────────
st.markdown("""
    <style>
    .block-container {
        padding: 0 !important;
        margin: 0 !important;
    }
    iframe {
        position: fixed !important;
        top: 0; left: 0;
        width: 100vw !important;
        height: 100vh !important;
        border: none !important;
        margin: 0;
        padding: 0;
        overflow: hidden;
        z-index: 9999;
    }
    header, footer {visibility: hidden;}
    </style>
""", unsafe_allow_html=True)

# ────────────────
# HTML + CSS + JS
# ────────────────
html_code = f"""
<!DOCTYPE html>
<html dir="rtl" lang="ar">
<head>
<meta charset="utf-8"/>
<link href="https://fonts.googleapis.com/css2?family=Tajawal:wght@300;400;500&display=swap" rel="stylesheet">
<style>
html, body {{
    margin: 0;
    padding: 0;
    font-family: 'Tajawal', sans-serif !important;
    background: linear-gradient(135deg, #f7f2ed 0%, #f0e7df 100%);
    width: 100%;
    height: 100%;
    overflow: hidden;
    direction: rtl;
}}


/* Header aligned to left */
.header {{
    position: fixed;
    top: 0;
    left: 0;  /* ✅ moved to left side */
    width: 100%;
    height: 90px;
    background: transparent;
    display: flex;
    justify-content: flex-start; /* ✅ aligned left */
    align-items: center;
    padding: 15px 40px;
    z-index: 10000;
}}

/* Logo */
.header img {{
    height: 60px;
    margin-right: 70px;
}}

/* Buttons */
/* 🔸 Buttons Style (Matches the image look) */
.header button {{
    background: transparent;
    color: #6b3e09;
    border: 1.8px solid #6b3e09;
    padding: 6px 22px;
    border-radius: 25px;
    font-size: 15px;
    cursor: pointer;
    margin-right: 10px;
    transition: all 0.3s ease;
    font-family: 'Tajawal', sans-serif;

}}

.header button:hover {{
    background-color: #6b3e09;
    color: #fff;
}}

.header button:focus {{
    outline: none;
}}

/* Make both buttons consistent */
.lang-btn {{
    background: transparent;
    color: #6b3e09;
    border: 1.8px solid #6b3e09;
}}

/* Main layout */
.main-container {{
    position: relative;
    width: 100vw;
    height: 100vh;
    overflow: hidden;
    margin: 0;
    padding: 0;
}}
.slide {{
    display: none;
    opacity: 0;
    transition: opacity 1s ease-in-out;
    position: absolute;
    top: 0; left: 0;
    width: 100%;
    height: 100%;
}}
.slide.active {{
    display: block;
    opacity: 1;
}}
.image-container {{
    position: absolute;
    top: 20px;
    left: 20px;
    width: 650px;
    height: auto;
    overflow: visible;
    z-index: 5;
}}
.image-container img {{
    width: 100%;
    height: auto;
    object-fit: contain;
    opacity: 1;
    border-radius: 10px;
    box-shadow: none;
}}
.text-container {{
    position: absolute;
    right: 8%;
    top: 50%;
    transform: translateY(-50%);
    width: 55%;
    max-width: 900px;
    text-align: right;
    z-index: 2;
}}
.divider {{
    display: flex;
    align-items: center;
    justify-content: flex-end;
    flex-direction: row-reverse;
    gap: 10px;
    margin-bottom: 20px;
}}
.divider::before {{
    content: "";
    width: 70px;
    height: 2px;
    background-color: #6b3e09;
    opacity: 0.8;
}}
.divider::after {{
    content: "";
    width: 30px;
    height: 2px;
    background-color: #6b3e09;
    opacity: 0.8;
}}
.divider span {{
    color: #7a7a7a;
    font-size: 18px;
    font-weight: 400;
}}
h1 {{
    color: #6b3e09;
    font-weight: 500;
    font-size: 42px;
    margin-bottom: 15px;
}}
p {{
    font-size: 20px;
    color: #4a4a4a;
    line-height: 1.8;
}}
.dots {{
    position: absolute;
    right: 8%;
    top: 70%;
    display: flex;
    justify-content: flex-end;
    gap: 8px;
    z-index: 5;
}}
.dot {{
    width: 30px;
    height: 4px;
    background: #bcbcbc;
    border-radius: 2px;
    cursor: pointer;
    transition: all 0.2s ease;
}}
.dot.active {{
    background: #a67c52;
    width: 50px;
}}
</style>
</head>
<body>

<!-- 🔹 Header with logo + buttons on the LEFT -->
<div class="header">
    <img src="data:image/png;base64,{load_image_as_base64('logo.png')}" alt="Logo">
    <button onclick="login()">تسجيل الدخول</button>
</div>

<!-- 🔹 Main content -->
<div class="main-container">

<!-- الصفحة الأولى -->
<div class="slide active">
    <div class="image-container">
        <img src="data:image/jpg;base64,{encoded_images[0]}" alt="Main Image"/>
    </div>
    <div class="text-container">
        <div class="divider"><span>مرحبًا بكم في</span></div>
        <h1>المنصة الذكية لمتابعة تكليفات القادة</h1>
        <h4>لدائرة الموارد البشرية في حكومة عجمان</h4>
        <p>تحليل دقيق، رؤية أوضح، قرارات أسرع.</p>
    </div>
</div>
<!-- النقاط -->
<div class="dots">
    <div class="dot active"></div>
    <div class="dot"></div>
    <div class="dot"></div>
    <div class="dot"></div>
    <div class="dot"></div>
    <div class="dot"></div>
</div>
</div>
<!-- باقي الشرائح -->
<div class="slide">
    <div class="image-container"><img src="data:image/jpg;base64,{encoded_images[1]}"/></div>
    <div class="text-container"><div class="divider"><span>تعرف على</span></div><h1>نظام متابعة الإدارات</h1><p> متابعة دقيقة لمهام الإدارات والاجتماعات لضمان سير العمل بكفاءة وتنظيم </p></div>
</div>
<div class="slide">
    <div class="image-container"><img src="data:image/jpg;base64,{encoded_images[2]}"/></div>
    <div class="text-container"><div class="divider"><span>نهج ذكي في</span></div><h1>نظام التنبيهات الإدارية</h1><p>عرض مباشر لحالة المهام والتحديثات لتسهيل المتابعة واتخاذ القرار بسرعة</p></div>
</div>
<div class="slide">
    <div class="image-container"><img src="data:image/jpg;base64,{encoded_images[3]}"/></div>
    <div class="text-container"><div class="divider"><span>استكشف مزايا</span></div><h1>لوحة متابعة الأداء</h1><p>كل مؤشر حكاية أداء — رؤية حيّة تختصر الطريق إلى القرار.</p></div>
</div>
<div class="slide">
    <div class="image-container"><img src="data:image/jpg;base64,{encoded_images[4]}"/></div>
    <div class="text-container"><div class="divider"><span>حلول مبتكرة في</span></div><h1>إدارة المهام والتسليمات</h1><p>نصة تنظّم المهام بين الإدارات وتتابع الإنجاز بخطوات واضحة وفعّالة</p></div>
</div>
<div class="slide">
    <div class="image-container"><img src="data:image/jpg;base64,{encoded_images[5]}"/></div>
    <div class="text-container"><div class="divider"><span>بوابتك الى</span></div><h1>لوحة متابعة المهام الإدارية</h1><p>تنظيم أسرع ومتابعة أدق</p></div>
</div>



<script>
let currentSlide = 0;
const slides = document.querySelectorAll('.slide');
const dots = document.querySelectorAll('.dot');

function showSlide(index) {{
    slides.forEach((slide, i) => {{
        slide.classList.remove('active');
        dots[i].classList.remove('active');
        if (i === index) {{
            slide.classList.add('active');
            dots[i].classList.add('active');
        }}
    }});
}}

dots.forEach((dot, i) => {{
    dot.addEventListener('click', () => {{
        currentSlide = i;
        showSlide(i);
    }});
}});

setInterval(() => {{
    currentSlide = (currentSlide + 1) % slides.length;
    showSlide(currentSlide);
}}, 10000);

function login() {{
    window.location.href = "?go=login";
}}

function toggleLanguage() {{
    alert("Switching to English version...");
}}
</script>

</body>
</html>
"""

components.html(html_code, height=0, width=0, scrolling=False)
