import pandas as pd
import os


def read_uploaded_files(upload_folder="uploads"):
    """
    Read all uploaded CSV/XLSX files
    and convert them into DataFrames
    """

    all_dataframes = {}

    try:

        # Get all files from uploads folder
        files = os.listdir(upload_folder)

        for file_name in files:

            file_path = os.path.join(
                upload_folder,
                file_name
            )

            # -----------------------------
            # Read CSV Files
            # -----------------------------
            if file_name.endswith(".csv"):

                df = pd.read_csv(file_path)

                # Clean column names
                df.columns = df.columns.str.strip()

                # Store dataframe
                all_dataframes[file_name] = df

            # -----------------------------
            # Read Excel Files
            # -----------------------------
            elif file_name.endswith(".xlsx"):

                df = pd.read_excel(file_path)

                # Clean column names
                df.columns = df.columns.str.strip()

                # Store dataframe
                all_dataframes[file_name] = df

        return all_dataframes
        print(all_dataframes)

    except Exception as e:

        print(f"Error reading uploaded files: {e}")

        return {}