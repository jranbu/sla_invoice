def detect_profile(file_name, df):

    try:

        # Convert to lowercase
        file_name = file_name.lower()

        columns = [
            col.lower()
            for col in df.columns
        ]

        # Combine filename + columns
        combined_text = (
            file_name + " " + " ".join(columns)
        )

        # DAILY PROFILE
        if (
            "dp2hrs" in combined_text
            or "dp24hrs" in combined_text
            or "daily profile" in combined_text
        ):

            return "DAILY_PROFILE"

        # BLOCK LOAD PROFILE
        elif (
            "lp8hrs" in combined_text
            or "lp12hrs" in combined_text
            or "block load" in combined_text
        ):

            return "BLOCK_LOAD"

        # BILLING PROFILE
        elif (
            "billing" in combined_text
            or "invoice" in combined_text
        ):

            return "BILLING"

        else:

            return "UNKNOWN"

    except Exception as e:

        print(f"Profile Detection Error: {e}")

        return "UNKNOWN"