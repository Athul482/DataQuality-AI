# app.py
# Home page: upload a dataset, validate it, and preview it.
# Run with:  streamlit run app.py

from pathlib import Path

import streamlit as st

from config import PREVIEW_ROWS
from modules.data_loader import DataLoadError, get_excel_sheet_names, load_dataset
from modules.data_profiler import dataset_overview
from modules.state import has_data, set_dataset, setup_page

SAMPLE_PATH = Path(__file__).parent / "sample_data" / "messy_customers.csv"

setup_page("DataQuality AI", "🩺", require_data=False)
st.caption("AI-powered dataset quality investigation. Upload a CSV or Excel file to begin.")

# ------------------------------------------------------------------ upload
left, right = st.columns([3, 1])

with left:
    uploaded = st.file_uploader("Upload a dataset", type=["csv", "xlsx"],
                                help="CSV or Excel (.xlsx), up to 50 MB.")

with right:
    st.write("")
    st.write("")
    use_sample = st.button("Try the sample dataset", use_container_width=True)

if uploaded is not None:
    sheet = 0
    if uploaded.name.lower().endswith(".xlsx"):
        try:
            sheets = get_excel_sheet_names(uploaded)
        except DataLoadError as error:
            st.error(str(error))
            st.stop()
        sheet = sheets[0] if len(sheets) == 1 else st.selectbox("Choose a sheet", sheets)

    upload_key = f"{uploaded.name}|{uploaded.size}|{sheet}"
    # Load only when the upload is new, so the sample button is not overridden.
    if upload_key != st.session_state["upload_key"]:
        try:
            with st.spinner("Loading your file..."):
                df = load_dataset(uploaded, uploaded.name, sheet)
        except DataLoadError as error:
            st.session_state["upload_key"] = upload_key
            st.error(str(error))
            st.stop()
        st.session_state["upload_key"] = upload_key
        set_dataset(df, uploaded.name, upload_key)
        st.rerun()

if use_sample:
    if not SAMPLE_PATH.exists():
        st.error("Sample file not found. Run: python sample_data\\create_sample_data.py")
    else:
        df = load_dataset(str(SAMPLE_PATH))
        set_dataset(df, SAMPLE_PATH.name, f"sample|{SAMPLE_PATH.name}")
        st.rerun()

# ----------------------------------------------------------------- preview
if not has_data():
    st.info("No dataset yet. Upload a file above, or click **Try the sample dataset**.")
    st.stop()

df = st.session_state["original_df"]
overview = dataset_overview(df)

st.success(f"Loaded **{st.session_state['filename']}**. Use the pages in the sidebar to investigate it.")

columns = st.columns(4)
with columns[0]:
    with st.container(border=True):
        st.metric("Rows", f"{overview['rows']:,}")
with columns[1]:
    with st.container(border=True):
        st.metric("Columns", overview["columns"])
with columns[2]:
    with st.container(border=True):
        st.metric("Missing cells", f"{overview['missing_cells']:,}",
                  f"{overview['missing_percent']}% of all cells", delta_color="off")
with columns[3]:
    with st.container(border=True):
        st.metric("Duplicate rows", f"{overview['duplicate_rows']:,}",
                  f"{overview['duplicate_percent']}% of rows", delta_color="off")

st.subheader("Dataset preview")
st.dataframe(df.head(PREVIEW_ROWS), use_container_width=True)
st.caption(f"Showing the first {min(PREVIEW_ROWS, len(df))} of {len(df):,} rows.")

with st.expander("Column names"):
    st.write(", ".join(f"`{c}`" for c in df.columns))