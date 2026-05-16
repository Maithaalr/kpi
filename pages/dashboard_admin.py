import streamlit as st
import pandas as pd
import base64
import os
import smtplib
from email.mime.text import MIMEText
from datetime import date, datetime
from database import conn, c

st.set_page_config(page_title="لوحة المتابعة", layout="wide")

if st.session_state.get("role") != "admin":
    st.switch_page("login_app.py")

# =========================
# المدراء الثابتين
# =========================
MANAGERS = {
    "صفية المحرزي": {
        "department": "إدارة نظم الموارد البشرية",
        "email": "mmaitha13@icloud.com"
    },

    "جلثم ال مندوس": {
        "department": "مكتب الاتصال المؤسسي",
        "email": "kalm@gmail.com"
    },

    "أحمد السويدي": {
        "department": "مكتب الاستراتيجية والمستقبل",
        "email": "ahals@gmail.com"
    },

    "حمد و عزه": {
        "department": "مكتب المدير العام",
        "email": "hamazza@gmail.com"
    },

    "فارس ال مندوس": {
        "department": "أدارة تمكين المواهب",
        "email": "faralm@gmail.com"
    },

    "عنود النعيمي": {
        "department": "إدارة السياسات الحوكمة والخدمات المساندة",
        "email": "aanoaln@gmail.com"
    }
}


# =========================
# إعدادات الإيميل
# =========================
EMAIL_SENDER = "maithaalremeithi307@gmail.com"
EMAIL_PASSWORD = "ohlo rjua rxeh ckww"
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587


# =========================
# تحديث الداتابيس
# =========================
def add_column_if_missing(column_name, column_type):
    existing_columns = pd.read_sql_query("PRAGMA table_info(tasks)", conn)["name"].tolist()
    if column_name not in existing_columns:
        c.execute(f"ALTER TABLE tasks ADD COLUMN {column_name} {column_type}")
        conn.commit()


add_column_if_missing("department", "TEXT")
add_column_if_missing("manager_email", "TEXT")
add_column_if_missing("created_at", "TEXT")
add_column_if_missing("submitted_at", "TEXT")
add_column_if_missing("file_path", "TEXT")
add_column_if_missing("manager_notes", "TEXT")
add_column_if_missing("review_status", "TEXT DEFAULT 'لم تتم المراجعة'")
add_column_if_missing("review_notes", "TEXT")
add_column_if_missing("reviewed_at", "TEXT")


def get_tasks():
    return pd.read_sql_query("SELECT * FROM tasks", conn)


def delay_days(row):
    due = pd.to_datetime(row["due_date"]).date()
    today = date.today()

    if pd.notna(row.get("submitted_at")) and row.get("submitted_at"):
        submitted = pd.to_datetime(row["submitted_at"]).date()
        diff = (submitted - due).days
    else:
        diff = (today - due).days

    return diff if diff > 0 else 0


def send_email(to_email, subject, body):
    msg = MIMEText(body, "plain", "utf-8")
    msg["Subject"] = subject
    msg["From"] = EMAIL_SENDER
    msg["To"] = to_email

    with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
        server.starttls()
        server.login(EMAIL_SENDER, EMAIL_PASSWORD)
        server.send_message(msg)


def get_base64_image(path):
    try:
        with open(path, "rb") as f:
            return base64.b64encode(f.read()).decode()
    except:
        return ""


ajman_logo_base64 = get_base64_image("ajman_hr_logo.png")
left_logo_base64 = get_base64_image("L.png")
divider_base64 = get_base64_image("j.png")


# =========================
# CSS
# =========================
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Cairo:wght@300;400;600;800&display=swap');

[data-testid="stSidebar"] {display: none;}
[data-testid="stSidebarCollapsedControl"] {display: none;}
#MainMenu {visibility: hidden;}
header {visibility: hidden;}
footer {visibility: hidden;}

html, body, * {
    font-family: 'Cairo', sans-serif !important;
    direction: rtl !important;
}

[data-testid="stAppViewContainer"] {
    background-color: #f8f3ed !important;
}

.block-container {
    padding-top: 25px !important;
    padding-left: 4rem !important;
    padding-right: 4rem !important;
}

.topbar {
    background-color: #4B2E05;
    border-radius: 0 0 22px 22px;
    padding: 18px 35px;
    margin-bottom: 70px;
    box-shadow: 0 4px 16px rgba(0,0,0,0.18);
}

.title-main {
    text-align: center;
    color: #4b3832;
    font-size: 36px;
    font-weight: 800;
    margin-bottom: 15px;
}

.kpi-grid {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 22px;
    margin-top: 25px;
    margin-bottom: 35px;
}

.kpi-card {
    background: white;
    border-radius: 20px;
    padding: 25px;
    text-align: center;
    box-shadow: 0 5px 20px rgba(0,0,0,0.08);
    border-bottom: 6px solid #4B2E05;
}

.kpi-title {
    color: #7a6a5d;
    font-size: 15px;
    margin-bottom: 10px;
}

.kpi-value {
    color: #4B2E05;
    font-size: 34px;
    font-weight: 800;
}

.section-card {
    background: white;
    border-radius: 20px;
    padding: 30px;
    box-shadow: 0 5px 20px rgba(0,0,0,0.08);
    margin-top: 25px;
}

div.stButton > button {
    background: #4B2E05 !important;
    color: white !important;
    border: none !important;
    border-radius: 12px !important;
    width: 130px !important;
    height: 58px !important;
    padding: 8px 10px !important;
    font-weight: 700 !important;
    font-size: 16px !important;
    text-align: center !important;
    white-space: normal !important;
}

div.stButton > button:hover {
    background: #7a4a10 !important;
    color: #ffc107 !important;
}
</style>
""", unsafe_allow_html=True)


# =========================
# Navbar بدون روابط خارجية
# =========================
st.markdown("<div class='topbar'>", unsafe_allow_html=True)

cols = st.columns([1.5, 1, 1, 1, 1, 1, 1, 1.5])

with cols[0]:
    if left_logo_base64:
        st.markdown(f"<img src='data:image/png;base64,{left_logo_base64}' width='120'>", unsafe_allow_html=True)

with cols[1]:
    if st.button("لوحة المؤشرات"):
        st.session_state.admin_page = "dashboard"
        st.rerun()

with cols[2]:
    if st.button("إضافة تكليف"):
        st.session_state.admin_page = "add_task"
        st.rerun()

with cols[3]:
    if st.button("متابعة التكليفات"):
        st.session_state.admin_page = "tasks"
        st.rerun()

with cols[4]:
    if st.button("مراجعة التسليمات"):
        st.session_state.admin_page = "review"
        st.rerun()

with cols[5]:
    if st.button("التأخيرات"):
        st.session_state.admin_page = "alerts"
        st.rerun()

with cols[6]:
    if st.button("خروج"):
        st.session_state.clear()
        st.switch_page("login_app.py")

with cols[7]:
    if ajman_logo_base64:
        st.markdown(f"<img src='data:image/png;base64,{ajman_logo_base64}' width='170'>", unsafe_allow_html=True)

st.markdown("</div>", unsafe_allow_html=True)


page = st.session_state.get("admin_page", "dashboard")


st.markdown("<div class='title-main'>نظام متابعة تكليفات الاجتماعات القيادية</div>", unsafe_allow_html=True)

if divider_base64:
    st.markdown(
        f"""
        <div style='text-align:center; margin-bottom:35px;'>
            <img src="data:image/png;base64,{divider_base64}" style="width:430px; max-width:60%;">
        </div>
        """,
        unsafe_allow_html=True
    )


# =========================
# Dashboard
# =========================
if page == "dashboard":
    st.subheader("لوحة المؤشرات العامة")

    df = get_tasks()

    if df.empty:
        total = submitted = pending = delayed = reviewed = rejected = reupload = 0
        completion_rate = 0
    else:
        df["أيام التأخير"] = df.apply(delay_days, axis=1)
        total = len(df)
        submitted = len(df[df["status"] == "تم التسليم"])
        pending = len(df[df["status"] != "تم التسليم"])
        delayed = len(df[df["أيام التأخير"] > 0])
        reviewed = len(df[df["review_status"] == "تمت المراجعة"])
        rejected = len(df[df["review_status"] == "مرفوض"])
        reupload = len(df[df["review_status"] == "طلب إعادة رفع"])
        completion_rate = round((submitted / total) * 100, 1) if total else 0

    st.markdown(f"""
    <div class="kpi-grid">
        <div class="kpi-card"><div class="kpi-title">إجمالي التكليفات</div><div class="kpi-value">{total}</div></div>
        <div class="kpi-card"><div class="kpi-title">إجمالي التسليمات</div><div class="kpi-value">{submitted}</div></div>
        <div class="kpi-card"><div class="kpi-title">لم يتم التسليم</div><div class="kpi-value">{pending}</div></div>
        <div class="kpi-card"><div class="kpi-title">إجمالي التأخيرات</div><div class="kpi-value">{delayed}</div></div>
        <div class="kpi-card"><div class="kpi-title">نسبة الإنجاز</div><div class="kpi-value">{completion_rate}%</div></div>
        <div class="kpi-card"><div class="kpi-title">تمت المراجعة</div><div class="kpi-value">{reviewed}</div></div>
        <div class="kpi-card"><div class="kpi-title">مرفوض</div><div class="kpi-value">{rejected}</div></div>
        <div class="kpi-card"><div class="kpi-title">طلب إعادة رفع</div><div class="kpi-value">{reupload}</div></div>
    </div>
    """, unsafe_allow_html=True)


# =========================
# إضافة تكليف
# =========================
elif page == "add_task":
    st.markdown("<div class='section-card'>", unsafe_allow_html=True)
    st.subheader("إضافة تكليف جديد")

    meeting_name = st.text_input("اسم الاجتماع / المحضر")
    task_name = st.text_area("وصف التكليف / المهمة")

    selected_manager = st.selectbox("اختيار المدير", list(MANAGERS.keys()))

    department = MANAGERS[selected_manager]["department"]
    manager_email = MANAGERS[selected_manager]["email"]

    st.info(f"الإدارة: {department}")
    st.info(f"إيميل المدير: {manager_email}")

    due_date = st.date_input("تاريخ التسليم")
    notes = st.text_area("تفاصيل إضافية / ملاحظات")

    if st.button("حفظ التكليف"):
        if meeting_name and task_name:
            created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            full_task = task_name
            if notes:
                full_task += f"\n\nملاحظات إضافية: {notes}"

            c.execute("""
                INSERT INTO tasks
                (
                    meeting_name, task_name, manager_name,
                    department, manager_email, due_date,
                    status, created_at, review_status
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                meeting_name,
                full_task,
                selected_manager,
                department,
                manager_email,
                str(due_date),
                "لم يتم التسليم",
                created_at,
                "لم تتم المراجعة"
            ))

            conn.commit()
            st.success("تم حفظ التكليف بنجاح")

            subject = "تكليف جديد في نظام متابعة التكليفات"
            body = f"""
السلام عليكم،

تم إسناد تكليف جديد لكم في نظام متابعة التكليفات.

اسم الاجتماع: {meeting_name}
التكليف: {full_task}
تاريخ التسليم المطلوب: {due_date}

يرجى الدخول إلى النظام والاطلاع على تفاصيل التكليف.

مع الشكر.
"""

            try:
                send_email(manager_email, subject, body)
                st.success("تم إرسال إيميل التكليف إلى المدير")
            except Exception as e:
                st.warning(f"تم حفظ التكليف، لكن فشل إرسال الإيميل: {e}")
        else:
            st.warning("يرجى تعبئة اسم الاجتماع والتكليف")

    st.markdown("</div>", unsafe_allow_html=True)


# =========================
# متابعة التكليفات
# =========================
elif page == "tasks":
    st.markdown("<div class='section-card'>", unsafe_allow_html=True)
    st.subheader("متابعة جميع التكليفات")

    df = get_tasks()

    if df.empty:
        st.info("لا توجد تكليفات حالياً")
    else:
        df["أيام التأخير"] = df.apply(delay_days, axis=1)

        col1, col2 = st.columns(2)
        with col1:
            manager_filter = st.selectbox("فلترة حسب المدير", ["الكل"] + list(MANAGERS.keys()))
        with col2:
            status_filter = st.selectbox("فلترة حسب الحالة", ["الكل", "لم يتم التسليم", "تم التسليم"])

        filtered = df.copy()

        if manager_filter != "الكل":
            filtered = filtered[filtered["manager_name"] == manager_filter]

        if status_filter != "الكل":
            filtered = filtered[filtered["status"] == status_filter]

        display_df = filtered[
            [
                "id",
                "meeting_name",
                "task_name",
                "manager_name",
                "department",
                "due_date",
                "status",
                "submitted_at",
                "review_status",
                "review_notes",
        "أيام التأخير"                             
            ]
        ].rename(columns={
            "id": "الرقم",
            "meeting_name": "اسم الاجتماع",
            "task_name": "التكليف",
            "manager_name": "اسم المدير",
            "department": "الإدارة",
            "due_date": "تاريخ التسليم",
            "status": "حالة التسليم",
            "submitted_at": "وقت التسليم",
            "review_status": "حالة المراجعة",
            "review_notes": "ملاحظات السكرتيرة",
    "أيام التأخير": "عدد أيام التأخير"        
        })

        st.dataframe(
            display_df,
            use_container_width=True
        )

    st.markdown("</div>", unsafe_allow_html=True)


# =========================
# مراجعة التسليمات
# =========================
elif page == "review":
    st.markdown("<div class='section-card'>", unsafe_allow_html=True)
    st.subheader("مراجعة الملفات المرفوعة")

    df = get_tasks()
    submitted_df = df[df["status"] == "تم التسليم"]

    if submitted_df.empty:
        st.info("لا توجد تسليمات مرفوعة حالياً")
    else:
        task_options = {
            f"{row['id']} - {row['manager_name']} - {row['task_name'][:50]}": row["id"]
            for _, row in submitted_df.iterrows()
        }

        selected = st.selectbox("اختاري التسليم", list(task_options.keys()))
        task_id = task_options[selected]
        task = submitted_df[submitted_df["id"] == task_id].iloc[0]

        st.write("**المدير:**", task["manager_name"])
        st.write("**الإدارة:**", task["department"])
        st.write("**اسم الاجتماع:**", task["meeting_name"])
        st.write("**التكليف:**", task["task_name"])
        st.write("**تاريخ التسليم المطلوب:**", task["due_date"])
        st.write("**وقت الرفع:**", task["submitted_at"])
        st.write("**ملاحظات المدير:**", task.get("manager_notes", ""))

        if task.get("file_path") and os.path.exists(task["file_path"]):
            with open(task["file_path"], "rb") as f:
                st.download_button(
                    "تحميل الملف المرفوع",
                    f,
                    file_name=os.path.basename(task["file_path"])
                )
        else:
            st.warning("لا يوجد ملف محفوظ أو الملف غير موجود")

        review_status = st.selectbox(
            "حالة المراجعة",
            ["لم تتم المراجعة", "تمت المراجعة", "مرفوض", "طلب إعادة رفع"]
        )

        review_notes = st.text_area("تعليقات السكرتيرة")

        if st.button("حفظ نتيجة المراجعة"):
            reviewed_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            new_status = "تم التسليم"
            if review_status == "طلب إعادة رفع":
                new_status = "لم يتم التسليم"

            c.execute("""
                UPDATE tasks
                SET review_status = ?,
                    review_notes = ?,
                    reviewed_at = ?,
                    status = ?
                WHERE id = ?
            """, (
                review_status,
                review_notes,
                reviewed_at,
                new_status,
                task_id
            ))

            conn.commit()
            st.success("تم حفظ نتيجة المراجعة")

    st.markdown("</div>", unsafe_allow_html=True)


# =========================
# المتأخرين + إرسال إيميل
# =========================
elif page == "alerts":
    st.markdown("<div class='section-card'>", unsafe_allow_html=True)
    st.subheader("التكليفات المتأخرة")

    df = get_tasks()

    if df.empty:
        st.info("لا توجد تكليفات")
    else:
        df["أيام التأخير"] = df.apply(delay_days, axis=1)

        late_df = df[
            (df["status"] != "تم التسليم") &
            (df["أيام التأخير"] > 0)
        ]

        if late_df.empty:
            st.success("لا توجد تكليفات متأخرة")
        else:
            st.dataframe(
                late_df[
                    [
                        "id", "manager_name", "manager_email",
                        "meeting_name", "task_name", "due_date", "أيام التأخير"
                    ]
                ],
                use_container_width=True
            )

            selected_late = st.selectbox(
                "اختاري المدير / التكليف لإرسال تنبيه",
                [
                    f"{row['id']} - {row['manager_name']} - {row['task_name'][:40]}"
                    for _, row in late_df.iterrows()
                ]
            )

            selected_id = int(selected_late.split(" - ")[0])
            row = late_df[late_df["id"] == selected_id].iloc[0]

            if st.button("إرسال إيميل تأخير"):
                subject = "تنبيه: تأخير في تسليم تكليف"
                body = f"""
السلام عليكم،

نود تذكيركم بوجود تكليف متأخر لم يتم تسليمه حتى الآن.

اسم الاجتماع: {row['meeting_name']}
التكليف: {row['task_name']}
تاريخ التسليم المطلوب: {row['due_date']}
عدد أيام التأخير: {row['أيام التأخير']} يوم

يرجى رفع التسليم في النظام في أقرب وقت.

مع الشكر.
"""

                try:
                    send_email(row["manager_email"], subject, body)
                    st.success(f"تم إرسال التنبيه إلى {row['manager_name']}")
                except Exception as e:
                    st.error(f"فشل إرسال الإيميل: {e}")

    st.markdown("</div>", unsafe_allow_html=True)