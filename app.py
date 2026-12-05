import streamlit as st
from datetime import date, datetime
from uuid import uuid4

st.set_page_config(
    page_title="Daily To-Do List",
    page_icon="✅",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---------------------------
# Session State initialization
# ---------------------------
if "tasks" not in st.session_state:
    st.session_state.tasks = []

if "editing_task_id" not in st.session_state:
    st.session_state.editing_task_id = None

if "task_filter" not in st.session_state:
    st.session_state.task_filter = "Semua"

PRIORITY_COLORS = {
    "Tinggi": "🔴",
    "Sedang": "🟠",
    "Rendah": "🟢",
}

def add_task(title, description, due_date, priority):
    st.session_state.tasks.append({
        "id": str(uuid4()),
        "title": title.strip(),
        "description": description.strip(),
        "due_date": due_date,
        "priority": priority,
        "completed": False,
        "created_at": datetime.now(),
    })

def delete_task(task_id):
    st.session_state.tasks = [
        task for task in st.session_state.tasks if task["id"] != task_id
    ]

def update_task(task_id, title, description, due_date, priority):
    for task in st.session_state.tasks:
        if task["id"] == task_id:
            task.update({
                "title": title.strip(),
                "description": description.strip(),
                "due_date": due_date,
                "priority": priority,
            })
            break
    st.session_state.editing_task_id = None

def toggle_task(task_id):
    for task in st.session_state.tasks:
        if task["id"] == task_id:
            task["completed"] = not task["completed"]
            break

# ---------------------------
# Styling
# ---------------------------
st.markdown("""
<style>
    .main .block-container {padding-top: 2rem; padding-bottom: 3rem;}
    .hero {
        padding: 1.5rem 1.7rem;
        border-radius: 18px;
        background: linear-gradient(120deg, #1e3a8a, #2563eb);
        color: white;
        margin-bottom: 1.2rem;
    }
    .hero h1 {color: white; margin: 0 0 .35rem 0; font-size: 2rem;}
    .hero p {color: #dbeafe; margin: 0;}
    .task-card {
        padding: 1rem 1.1rem;
        border: 1px solid rgba(128,128,128,.25);
        border-radius: 14px;
        margin-bottom: .65rem;
    }
    .muted {opacity: .72; font-size: .9rem;}
    div[data-testid="stMetric"] {
        border: 1px solid rgba(128,128,128,.2);
        padding: 13px 15px;
        border-radius: 13px;
    }
</style>
""", unsafe_allow_html=True)

# ---------------------------
# Header
# ---------------------------
st.markdown("""
<div class="hero">
    <h1>✅ Daily To-Do List</h1>
    <p>Atur aktivitas harianmu, selesaikan satu tugas demi satu tugas.</p>
</div>
""", unsafe_allow_html=True)

today = date.today()
tasks = st.session_state.tasks
total = len(tasks)
completed = sum(1 for task in tasks if task["completed"])
pending = total - completed
progress = completed / total if total else 0

# ---------------------------
# Dashboard
# ---------------------------
st.subheader("Ringkasan Tugas")
m1, m2, m3, m4 = st.columns(4)
m1.metric("Total Tugas", total)
m2.metric("Belum Selesai", pending)
m3.metric("Sudah Selesai", completed)
m4.metric("Progres", f"{progress * 100:.0f}%")
st.progress(progress, text=f"{completed} dari {total} tugas selesai")

st.divider()

# ---------------------------
# Sidebar: add task form
# ---------------------------
with st.sidebar:
    st.header("➕ Tambah Tugas")
    with st.form("add_task_form", clear_on_submit=True):
        new_title = st.text_input("Nama tugas *", placeholder="Contoh: Belajar Python")
        new_description = st.text_area("Deskripsi", placeholder="Catatan tambahan (opsional)")
        new_due_date = st.date_input("Tanggal pengerjaan", value=today)
        new_priority = st.selectbox("Prioritas", ["Rendah", "Sedang", "Tinggi"], index=1)
        submitted = st.form_submit_button("Tambah Tugas", use_container_width=True, type="primary")

        if submitted:
            if not new_title.strip():
                st.error("Nama tugas wajib diisi.")
            else:
                add_task(new_title, new_description, new_due_date, new_priority)
                st.success("Tugas berhasil ditambahkan.")
                st.rerun()

    st.divider()
    st.caption("💡 Data tersimpan di Session State selama sesi aplikasi aktif. Data tidak disimpan permanen dan dapat hilang saat sesi berakhir atau aplikasi di-reset.")
    if st.button("Reset Semua Tugas", use_container_width=True):
        st.session_state.confirm_reset = True

    if st.session_state.get("confirm_reset", False):
        st.warning("Yakin ingin menghapus seluruh tugas?")
        c1, c2 = st.columns(2)
        if c1.button("Ya, reset", type="primary", use_container_width=True):
            st.session_state.tasks = []
            st.session_state.editing_task_id = None
            st.session_state.confirm_reset = False
            st.rerun()
        if c2.button("Batal", use_container_width=True):
            st.session_state.confirm_reset = False
            st.rerun()

# ---------------------------
# Task list and filters
# ---------------------------
st.subheader("Daftar Tugas")

filter_col, sort_col = st.columns([2, 2])
with filter_col:
    selected_filter = st.selectbox(
        "Filter tugas",
        ["Semua", "Belum Selesai", "Selesai", "Prioritas Tinggi"],
        label_visibility="collapsed",
    )
with sort_col:
    sort_by = st.selectbox(
        "Urutkan",
        ["Tanggal terdekat", "Prioritas tertinggi", "Terbaru ditambahkan"],
        label_visibility="collapsed",
    )

visible_tasks = tasks[:]
if selected_filter == "Belum Selesai":
    visible_tasks = [t for t in visible_tasks if not t["completed"]]
elif selected_filter == "Selesai":
    visible_tasks = [t for t in visible_tasks if t["completed"]]
elif selected_filter == "Prioritas Tinggi":
    visible_tasks = [t for t in visible_tasks if t["priority"] == "Tinggi"]

priority_order = {"Tinggi": 0, "Sedang": 1, "Rendah": 2}
if sort_by == "Tanggal terdekat":
    visible_tasks.sort(key=lambda t: (t["due_date"], t["completed"]))
elif sort_by == "Prioritas tertinggi":
    visible_tasks.sort(key=lambda t: (priority_order[t["priority"]], t["due_date"]))
else:
    visible_tasks.sort(key=lambda t: t["created_at"], reverse=True)

if not visible_tasks:
    st.info("Belum ada tugas pada kategori ini. Tambahkan tugas melalui formulir di sidebar.")
else:
    for task in visible_tasks:
        task_id = task["id"]
        is_editing = st.session_state.editing_task_id == task_id

        with st.container(border=True):
            if is_editing:
                st.markdown("**✏️ Edit Tugas**")
                with st.form(f"edit_form_{task_id}"):
                    edit_title = st.text_input("Nama tugas", value=task["title"])
                    edit_description = st.text_area("Deskripsi", value=task["description"])
                    edit_date = st.date_input("Tanggal pengerjaan", value=task["due_date"], key=f"date_{task_id}")
                    priorities = ["Rendah", "Sedang", "Tinggi"]
                    edit_priority = st.selectbox(
                        "Prioritas", priorities,
                        index=priorities.index(task["priority"]),
                        key=f"priority_{task_id}",
                    )
                    save_col, cancel_col = st.columns(2)
                    save = save_col.form_submit_button("Simpan Perubahan", type="primary", use_container_width=True)
                    cancel = cancel_col.form_submit_button("Batal", use_container_width=True)

                    if save:
                        if not edit_title.strip():
                            st.error("Nama tugas wajib diisi.")
                        else:
                            update_task(task_id, edit_title, edit_description, edit_date, edit_priority)
                            st.success("Tugas berhasil diperbarui.")
                            st.rerun()
                    if cancel:
                        st.session_state.editing_task_id = None
                        st.rerun()
            else:
                title_col, status_col = st.columns([5, 1])
                with title_col:
                    title_text = f"~~{task['title']}~~" if task["completed"] else task["title"]
                    st.markdown(f"### {title_text}")
                    st.caption(
                        f"{PRIORITY_COLORS[task['priority']]} Prioritas {task['priority']}  ·  "
                        f"📅 {task['due_date'].strftime('%d %B %Y')}"
                    )
                    if task["description"]:
                        st.write(task["description"])
                    if not task["completed"] and task["due_date"] < today:
                        st.warning("Tugas ini melewati tanggal pengerjaan.")
                    elif task["completed"]:
                        st.success("Tugas telah selesai.")
                with status_col:
                    st.write("")
                    st.write("")
                    st.checkbox(
                        "Selesai",
                        value=task["completed"],
                        key=f"done_{task_id}",
                        on_change=toggle_task,
                        args=(task_id,),
                    )
                    edit_col, delete_col = st.columns(2)
                    if edit_col.button("✏️", key=f"edit_{task_id}", help="Edit tugas"):
                        st.session_state.editing_task_id = task_id
                        st.rerun()
                    if delete_col.button("🗑️", key=f"delete_{task_id}", help="Hapus tugas"):
                        st.session_state[f"confirm_delete_{task_id}"] = True
                        st.rerun()

                if st.session_state.get(f"confirm_delete_{task_id}", False):
                    st.warning(f"Apakah kamu yakin ingin menghapus tugas '{task['title']}'?")
                    yes_col, no_col = st.columns(2)
                    if yes_col.button("Ya, hapus", key=f"yes_delete_{task_id}", type="primary"):
                        delete_task(task_id)
                        st.session_state[f"confirm_delete_{task_id}"] = False
                        st.success("Tugas berhasil dihapus.")
                        st.rerun()
                    if no_col.button("Batal", key=f"no_delete_{task_id}"):
                        st.session_state[f"confirm_delete_{task_id}"] = False
                        st.rerun()

st.divider()
st.caption("Daily To-Do List · Dibuat dengan Python + Streamlit · Penyimpanan sementara menggunakan st.session_state")
