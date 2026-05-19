import streamlit as st
import os 
# ----------------------
# Service Imports
# ----------------------
from services.csv_processor import read_uploaded_files

from services.profile_detector import detect_profile

from services.calculations import (
    calculate_daily_profile_sla,
    calculate_block_load_sla,
    calculate_billing_profile_sla
)

# ----------------------
# Create Required Folders
# ----------------------
UPLOAD_FOLDER = "uploads"
OUTPUT_FOLDER = "outputs"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

# ----------------------
# Page Config
# ----------------------
st.set_page_config(
    page_title="SLA Invoice AI",
    layout="wide"
)

# ----------------------
# Custom CSS
# ----------------------
st.markdown("""
    <style>
    .navbar {
        display: flex;
        align-items: center;
        justify-content: space-between;
        padding: 10px 20px;
        background-color: #0E1A40;
        border-radius: 10px;
    }

    .navbar-center {
        font-size: 28px;
        font-weight: bold;
        color: white;
        text-align: center;
        flex: 1;
        margin-top: 10px;
    }

    .upload-box {
        margin-top: 40px;
        padding: 30px;
        border: 2px dashed #aaa;
        border-radius: 15px;
        text-align: center;
        background-color: #f9f9f9;
    }

    .uploaded-file {
        background-color: #eef2ff;
        padding: 10px;
        border-radius: 8px;
        margin-bottom: 8px;
    }

    .result-box {
        background-color: #f4fdf4;
        padding: 15px;
        border-radius: 10px;
        margin-top: 10px;
        margin-bottom: 20px;
    }
    </style>
""", unsafe_allow_html=True)

# ----------------------
# Navbar Layout
# ----------------------
col1, col2, col3 = st.columns([1, 3, 1])

with col1:
    st.image("assets/OIP.webp", width=180)

with col2:
    st.markdown(
        "<div class='navbar-center'>SLA Invoice Document AI</div>",
        unsafe_allow_html=True
    )

with col3:
    st.write("")

# ----------------------
# Spacer
# ----------------------
st.write("")
st.write("")

# ----------------------
# Upload Section
# ----------------------
st.markdown("<div class='upload-box'>", unsafe_allow_html=True)

st.subheader("Upload Required Files")

uploaded_files = st.file_uploader(
    "Upload SLA Data / Screenshots",
    type=["png", "jpg", "jpeg", "xlsx", "csv", "pdf"],
    accept_multiple_files=True
)

st.write("")

# ----------------------
# Show Uploaded Files
# ----------------------
if uploaded_files:

    st.write("### Uploaded Files")

    for uploaded_file in uploaded_files:

        st.markdown(
            f"<div class='uploaded-file'>📄 {uploaded_file.name}</div>",
            unsafe_allow_html=True
        )

# ----------------------
# Generate Invoice Button
# ----------------------
if st.button("Generate Invoice"):

    if uploaded_files:

        saved_files = []

        # ----------------------
        # Save Uploaded Files
        # ----------------------
        for uploaded_file in uploaded_files:

            save_path = os.path.join(
                UPLOAD_FOLDER,
                uploaded_file.name
            )

            with open(save_path, "wb") as f:
                f.write(uploaded_file.getbuffer())

            saved_files.append(save_path)

        st.success("Files uploaded successfully ✅")

        # ----------------------
        # Read Uploaded Files
        # ----------------------
        all_dataframes = read_uploaded_files()

        # ----------------------
        # Process Each File
        # ----------------------
        for file_name, df in all_dataframes.items():

            st.write("---")
            st.write(f"## Processing File: {file_name}")

            # ----------------------
            # Display DataFrame
            # ----------------------
            st.write("### File Preview")

            st.dataframe(df)

            # ----------------------
            # Detect Profile
            # ----------------------
            profile = detect_profile(
                file_name,
                df
            )

            st.info(f"Detected Profile: {profile}")

            # ----------------------
            # DAILY PROFILE
            # ----------------------
            if profile == "DAILY_PROFILE":

                result = calculate_daily_profile_sla(df)

                st.write("### SLA Results")

                st.json(result)

            # ----------------------
            # BLOCK LOAD PROFILE
            # ----------------------
            elif profile == "BLOCK_LOAD":

                result = calculate_block_load_sla(df)

                st.write("### SLA Results")

                st.json(result)

            # ----------------------
            # BILLING PROFILE
            # ----------------------
            elif profile == "BILLING":

                result = calculate_billing_profile_sla(df)

                st.write("### SLA Results")

                st.json(result)

            # ----------------------
            # UNKNOWN PROFILE
            # ----------------------
            else:

                st.warning(
                    f"Unknown profile detected for file: {file_name}"
                )

    else:

        st.warning("Please upload at least one file ⚠️")

st.markdown("</div>", unsafe_allow_html=True)

# ----------------------
# Footer
# ----------------------
st.write("")
st.write("---")
st.caption("© 2026 SLA Invoice Automation Tool")

