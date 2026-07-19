"""
FileVault — A Simple File Manager
Built with Streamlit • CRUD operations on local text files
"""

import streamlit as st
from pathlib import Path
from datetime import datetime

# ----------------------------------------------------------------------
# CONFIG
# ----------------------------------------------------------------------
WORKSPACE = Path("filevault_workspace")
WORKSPACE.mkdir(exist_ok=True)

st.set_page_config(
    page_title="FileVault — File Manager",
    page_icon="🗂️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ----------------------------------------------------------------------
# STYLE
# ----------------------------------------------------------------------
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700&family=Inter:wght@400;500;600&display=swap');

    html, body, [class*="css"]  {
        font-family: 'Inter', sans-serif;
    }

    #MainMenu, footer, header {visibility: hidden;}

    .hero {
        background: linear-gradient(120deg, #6C63FF 0%, #8B5CF6 50%, #A855F7 100%);
        padding: 2.5rem 2.5rem;
        border-radius: 20px;
        margin-bottom: 1.8rem;
        box-shadow: 0 10px 30px rgba(108, 99, 255, 0.25);
    }
    .hero h1 {
        font-family: 'Poppins', sans-serif;
        color: white;
        font-size: 2.4rem;
        font-weight: 700;
        margin-bottom: 0.3rem;
    }
    .hero p {
        color: rgba(255,255,255,0.9);
        font-size: 1.05rem;
        margin: 0;
    }

    div[data-testid="stMetric"] {
        background: white;
        border: 1px solid #eee;
        padding: 1rem 1.2rem;
        border-radius: 14px;
        box-shadow: 0 4px 14px rgba(0,0,0,0.04);
    }

    .stTabs [data-baseweb="tab-list"] {
        gap: 6px;
    }
    .stTabs [data-baseweb="tab"] {
        height: 46px;
        padding: 0 20px;
        border-radius: 10px 10px 0 0;
        font-weight: 600;
        font-family: 'Poppins', sans-serif;
    }
    .stTabs [aria-selected="true"] {
        background-color: #6C63FF !important;
        color: white !important;
    }

    div[data-testid="stForm"] {
        background: #fafaff;
        border: 1px solid #ececff;
        border-radius: 16px;
        padding: 1.6rem;
    }

    .stButton>button {
        border-radius: 10px;
        font-weight: 600;
        padding: 0.5rem 1.4rem;
        border: none;
        background: linear-gradient(120deg, #6C63FF, #8B5CF6);
        color: white;
        transition: 0.2s ease;
    }
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 16px rgba(108, 99, 255, 0.35);
    }

    .file-card {
        background: white;
        border: 1px solid #eee;
        border-radius: 12px;
        padding: 0.7rem 1rem;
        margin-bottom: 0.5rem;
        font-size: 0.9rem;
        box-shadow: 0 2px 8px rgba(0,0,0,0.03);
    }
    .sidebar-title {
        font-family: 'Poppins', sans-serif;
        font-weight: 600;
        font-size: 1.1rem;
        margin-bottom: 0.6rem;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ----------------------------------------------------------------------
# HELPERS
# ----------------------------------------------------------------------
def list_files():
    return sorted([p for p in WORKSPACE.iterdir() if p.is_file()])


def human_size(num_bytes):
    for unit in ["B", "KB", "MB", "GB"]:
        if num_bytes < 1024:
            return f"{num_bytes:.0f} {unit}"
        num_bytes /= 1024
    return f"{num_bytes:.1f} TB"


def toast_success(msg):
    st.success(f"✅ {msg}")


def toast_error(msg):
    st.error(f"⚠️ {msg}")


# ----------------------------------------------------------------------
# HERO HEADER
# ----------------------------------------------------------------------
st.markdown(
    """
    <div class="hero">
        <h1>🗂️ FileVault</h1>
        <p>A clean, minimal file manager — create, read, update, and delete text files with ease.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

# ----------------------------------------------------------------------
# METRICS
# ----------------------------------------------------------------------
files = list_files()
total_size = sum(f.stat().st_size for f in files)

m1, m2, m3 = st.columns(3)
m1.metric("📄 Total Files", len(files))
m2.metric("💾 Storage Used", human_size(total_size))
m3.metric("🕒 Last Updated", datetime.now().strftime("%I:%M %p"))

st.write("")

# ----------------------------------------------------------------------
# SIDEBAR — FILE BROWSER
# ----------------------------------------------------------------------
with st.sidebar:
    st.markdown('<div class="sidebar-title">📁 Workspace Files</div>', unsafe_allow_html=True)
    if not files:
        st.caption("No files yet. Create one to get started!")
    else:
        for f in files:
            stat = f.stat()
            st.markdown(
                f"""
                <div class="file-card">
                    <b>{f.name}</b><br>
                    <span style="color:#888;">{human_size(stat.st_size)} · {datetime.fromtimestamp(stat.st_mtime).strftime('%b %d, %H:%M')}</span>
                </div>
                """,
                unsafe_allow_html=True,
            )
    st.markdown("---")
    st.caption("All files are stored locally in `filevault_workspace/`")

# ----------------------------------------------------------------------
# MAIN TABS
# ----------------------------------------------------------------------
tab_create, tab_read, tab_update, tab_delete = st.tabs(
    ["✨ Create", "📖 Read", "✏️ Update", "🗑️ Delete"]
)

# ---------------- CREATE ----------------
with tab_create:
    st.subheader("Create a new file")
    with st.form("create_form", clear_on_submit=True):
        name = st.text_input("File name", placeholder="e.g. notes.txt")
        content = st.text_area("Content", placeholder="Write something...", height=180)
        submitted = st.form_submit_button("Create File 🚀")

    if submitted:
        if not name.strip():
            toast_error("Please enter a file name.")
        else:
            path = WORKSPACE / name.strip()
            if path.exists():
                toast_error(f"A file named '{name}' already exists.")
            else:
                try:
                    path.write_text(content)
                    toast_success(f"File '{name}' created successfully!")
                    st.rerun()
                except Exception as err:
                    toast_error(f"Could not create file: {err}")

# ---------------- READ ----------------
with tab_read:
    st.subheader("Read a file")
    if not files:
        st.info("No files available to read yet.")
    else:
        selected = st.selectbox("Choose a file", [f.name for f in files])
        if selected:
            path = WORKSPACE / selected
            try:
                content = path.read_text()
                st.code(content or "(empty file)", language=None)
                st.download_button(
                    "⬇️ Download file",
                    data=content,
                    file_name=selected,
                    use_container_width=False,
                )
            except Exception as err:
                toast_error(f"Could not read file: {err}")

# ---------------- UPDATE ----------------
with tab_update:
    st.subheader("Update a file")
    if not files:
        st.info("No files available to update yet.")
    else:
        selected = st.selectbox("Choose a file to update", [f.name for f in files], key="update_select")
        path = WORKSPACE / selected

        action = st.radio(
            "What would you like to do?",
            ["Rename", "Append content", "Overwrite content"],
            horizontal=True,
        )

        if action == "Rename":
            with st.form("rename_form"):
                new_name = st.text_input("New file name")
                go = st.form_submit_button("Rename ✅")
            if go:
                if not new_name.strip():
                    toast_error("Please enter a new file name.")
                else:
                    new_path = WORKSPACE / new_name.strip()
                    if new_path.exists():
                        toast_error(f"A file named '{new_name}' already exists.")
                    else:
                        try:
                            path.rename(new_path)
                            toast_success(f"Renamed to '{new_name}'.")
                            st.rerun()
                        except Exception as err:
                            toast_error(f"Rename failed: {err}")

        elif action == "Append content":
            with st.form("append_form"):
                extra = st.text_area("Content to append", height=140)
                go = st.form_submit_button("Append ➕")
            if go:
                try:
                    with open(path, "a") as fs:
                        fs.write("\n" + extra)
                    toast_success("Content appended successfully.")
                    st.rerun()
                except Exception as err:
                    toast_error(f"Append failed: {err}")

        else:  # Overwrite
            current = path.read_text()
            with st.form("overwrite_form"):
                new_content = st.text_area("New content (replaces everything)", value=current, height=180)
                go = st.form_submit_button("Overwrite 🔄")
            if go:
                try:
                    path.write_text(new_content)
                    toast_success("File overwritten successfully.")
                    st.rerun()
                except Exception as err:
                    toast_error(f"Overwrite failed: {err}")

# ---------------- DELETE ----------------
with tab_delete:
    st.subheader("Delete a file")
    if not files:
        st.info("No files available to delete.")
    else:
        selected = st.selectbox("Choose a file to delete", [f.name for f in files], key="delete_select")
        confirm = st.checkbox(f"I understand this will permanently delete '{selected}'")
        if st.button("Delete File 🗑️", disabled=not confirm):
            try:
                (WORKSPACE / selected).unlink()
                toast_success(f"'{selected}' deleted successfully.")
                st.rerun()
            except Exception as err:
                toast_error(f"Delete failed: {err}")

# ----------------------------------------------------------------------
# FOOTER
# ----------------------------------------------------------------------
st.write("")
st.markdown(
    """
    <div style="text-align:center; color:#999; font-size:0.85rem; padding-top:1rem;">
        Built with ❤️ using Python & Streamlit — FileVault File Manager
    </div>
    """,
    unsafe_allow_html=True,
)