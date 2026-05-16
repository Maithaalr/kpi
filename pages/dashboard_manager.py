import streamlit as st
import pandas as pd
import base64
import os
from datetime import date, datetime
from database import conn, c, UPLOAD_DIR

st.set_page_config(page_title="لوحة المدير", layout="wide")

if st.session_state.get("role") != "manager":
    st.switch_page("login_app.py")

manager_name = st.session_state["manager_name"]


def get_tasks():
    return pd.read_sql_query(
        "SELECT * FROM tasks WHERE manager_name = ? ORDER BY due_date ASC",
        conn,
        params=(manager_name,)
    )


def delay_days(row):
    due = pd.to_datetime(row["due_date"]).date()
    today = date.today()

    if pd.notna(row.get("submitted_at")) and row.get("submitted_at"):
        submitted = pd.to_datetime(row["submitted_at"]).date()
        diff = (submitted - due).days
    else:
        diff = (today - due).days

    return diff if diff > 0 else 0


def get_base64_image(path):
    try:
        with open(path, "rb") as f:
            return base64.b64encode(f.read()).decode()
    except:
        return ""


ajman_logo_base64 = get_base64_image("ajman_hr_logo.png")
left_logo_base64 = get_base64_image("L.png")
divider_base64 = get_base64_image("j.png")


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

.subtitle {
    text-align: center;
    color: #7a6a5d;
    font-size: 18px;
    margin-bottom: 20px;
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
    width: 150px !important;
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
# Navbar
# =========================
st.markdown("<div class='topbar'>", unsafe_allow_html=True)

cols = st.columns([1.5, 1, 1, 1, 1, 1.5])

with cols[0]:
    if left_logo_base64:
        st.markdown(
            f"<img src='data:image/png;base64,{left_logo_base64}' width='120'>",
            unsafe_allow_html=True
        )

with cols[1]:
    if st.button("لوحة المؤشرات"):
        st.session_state.manager_page = "dashboard"
        st.rerun()

with cols[2]:
    if st.button("متابعة التكليفات"):
        st.session_state.manager_page = "tasks"
        st.rerun()

with cols[3]:
    if st.button("مراجعة التسليمات"):
        st.session_state.manager_page = "review"
        st.rerun()

with cols[4]:
    if st.button("خروج"):
        st.session_state.clear()
        st.switch_page("login_app.py")

with cols[5]:
    if ajman_logo_base64:
        st.markdown(
            f"<img src='data:image/png;base64,{ajman_logo_base64}' width='170'>",
            unsafe_allow_html=True
        )

st.markdown("</div>", unsafe_allow_html=True)


page = st.session_state.get("manager_page", "dashboard")

st.markdown("<div class='title-main'>لوحة متابعة تكليفاتي</div>", unsafe_allow_html=True)
st.markdown(f"<div class='subtitle'>مرحباً {manager_name}</div>", unsafe_allow_html=True)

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
# Dashboard المدير
# =========================
if page == "dashboard":
    st.subheader("لوحة المؤشرات الخاصة بي")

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
        <div class="kpi-card"><div class="kpi-title">إجمالي تكليفاتي</div><div class="kpi-value">{total}</div></div>
        <div class="kpi-card"><div class="kpi-title">تم التسليم</div><div class="kpi-value">{submitted}</div></div>
        <div class="kpi-card"><div class="kpi-title">لم يتم التسليم</div><div class="kpi-value">{pending}</div></div>
        <div class="kpi-card"><div class="kpi-title">التكليفات المتأخرة</div><div class="kpi-value">{delayed}</div></div>
        <div class="kpi-card"><div class="kpi-title">نسبة الإنجاز</div><div class="kpi-value">{completion_rate}%</div></div>
        <div class="kpi-card"><div class="kpi-title">تمت المراجعة</div><div class="kpi-value">{reviewed}</div></div>
        <div class="kpi-card"><div class="kpi-title">مرفوض</div><div class="kpi-value">{rejected}</div></div>
        <div class="kpi-card"><div class="kpi-title">طلب إعادة رفع</div><div class="kpi-value">{reupload}</div></div>
    </div>
    """, unsafe_allow_html=True)


# =========================
# متابعة التكليفات + رفع التسليم
# =========================
elif page == "tasks":
    st.markdown("<div class='section-card'>", unsafe_allow_html=True)
    st.subheader("متابعة التكليفات ورفع التسليم")

    df = get_tasks()

    if df.empty:
        st.info("لا توجد تكليفات حالياً")
    else:
        df["أيام التأخير"] = df.apply(delay_days, axis=1)

        display_df = df[
            [
                "id",
                "meeting_name",
                "task_name",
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
            "due_date": "تاريخ التسليم",
            "status": "حالة التسليم",
            "submitted_at": "وقت التسليم",
            "review_status": "حالة المراجعة",
            "review_notes": "ملاحظات السكرتيرة",
            "أيام التأخير": "عدد أيام التأخير"
        })

        st.dataframe(display_df, use_container_width=True)

        st.divider()

        pending_df = df[df["status"] != "تم التسليم"]

        if pending_df.empty:
            st.success("لا توجد تكليفات معلقة للتسليم")
        else:
            options = {
                f"{row['id']} - {row['task_name'][:60]} - تاريخ التسليم: {row['due_date']}": row["id"]
                for _, row in pending_df.iterrows()
            }

            selected = st.selectbox("اختيار التكليف للتسليم", list(options.keys()))
            task_id = options[selected]

            selected_task = pending_df[pending_df["id"] == task_id].iloc[0]

            st.info(f"اسم الاجتماع: {selected_task['meeting_name']}")
            st.info(f"تاريخ التسليم: {selected_task['due_date']}")
            st.write("**تفاصيل التكليف:**")
            st.write(selected_task["task_name"])

            uploaded_file = st.file_uploader(
                "رفع ملف التسليم",
                type=["pdf", "docx", "xlsx", "pptx", "png", "jpg", "jpeg", "zip"]
            )

            manager_notes = st.text_area("ملاحظات عند التسليم")

            if st.button("تسليم التكليف"):
                if uploaded_file:
                    safe_name = uploaded_file.name.replace(" ", "_")
                    final_name = f"task_{task_id}_{datetime.now().strftime('%Y%m%d_%H%M%S')}_{safe_name}"
                    file_path = os.path.join(UPLOAD_DIR, final_name)

                    with open(file_path, "wb") as f:
                        f.write(uploaded_file.getbuffer())

                    submitted_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

                    c.execute("""
                        UPDATE tasks
                        SET status = 'تم التسليم',
                            submitted_at = ?,
                            file_path = ?,
                            manager_notes = ?,
                            review_status = 'لم تتم المراجعة',
                            review_notes = '',
                            reviewed_at = ''
                        WHERE id = ?
                    """, (
                        submitted_at,
                        file_path,
                        manager_notes,
                        task_id
                    ))

                    conn.commit()
                    st.success("تم رفع التسليم بنجاح")
                    st.rerun()
                else:
                    st.warning("يرجى رفع الملف أولاً")

    st.markdown("</div>", unsafe_allow_html=True)


# =========================
# مراجعة التسليمات عند المدير
# =========================
elif page == "review":
    st.markdown("<div class='section-card'>", unsafe_allow_html=True)
    st.subheader("نتائج مراجعة التسليمات")

    df = get_tasks()

    if df.empty:
        st.info("لا توجد تكليفات حالياً")
    else:
        reviewed_df = df[
            (df["status"] == "تم التسليم") |
            (df["review_status"].isin(["تمت المراجعة", "مرفوض", "طلب إعادة رفع"]))
        ]

        if reviewed_df.empty:
            st.info("لا توجد تسليمات تمت مراجعتها حالياً")
        else:
            review_display = reviewed_df[
                [
                    "id",
                    "meeting_name",
                    "task_name",
                    "due_date",
                    "submitted_at",
                    "review_status",
                    "review_notes",
                    "reviewed_at"
                ]
            ].rename(columns={
                "id": "الرقم",
                "meeting_name": "اسم الاجتماع",
                "task_name": "التكليف",
                "due_date": "تاريخ التسليم",
                "submitted_at": "وقت التسليم",
                "review_status": "حالة المراجعة",
                "review_notes": "ملاحظات السكرتيرة",
                "reviewed_at": "وقت المراجعة"
            })

            st.dataframe(review_display, use_container_width=True)

            selected_review = st.selectbox(
                "اختيار تسليم لعرض تفاصيل المراجعة",
                [
                    f"{row['id']} - {row['task_name'][:60]}"
                    for _, row in reviewed_df.iterrows()
                ]
            )

            selected_id = int(selected_review.split(" - ")[0])
            row = reviewed_df[reviewed_df["id"] == selected_id].iloc[0]

            st.write("**اسم الاجتماع:**", row["meeting_name"])
            st.write("**التكليف:**", row["task_name"])
            st.write("**حالة المراجعة:**", row["review_status"])
            st.write("**ملاحظات السكرتيرة:**", row.get("review_notes", ""))
            st.write("**وقت المراجعة:**", row.get("reviewed_at", ""))

            if row.get("file_path") and os.path.exists(row["file_path"]):
                with open(row["file_path"], "rb") as f:
                    st.download_button(
                        "تحميل الملف الذي تم تسليمه",
                        f,
                        file_name=os.path.basename(row["file_path"])
                    )

    st.markdown("</div>", unsafe_allow_html=True)
