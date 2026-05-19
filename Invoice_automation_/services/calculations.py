# ---------------------------------------------------
# DAILY PROFILE SLA
# ---------------------------------------------------

# ---------------------------------------------------
# DAILY PROFILE SLA
# ---------------------------------------------------

def calculate_daily_profile_sla(df):

    try:

        # --------------------------------
        # Take Latest Month Only
        # --------------------------------
        latest_df = df.iloc[0]

        # --------------------------------
        # Devices
        # --------------------------------
        total_devices = latest_df["Devices"]

        # --------------------------------
        # Daily Profile
        # --------------------------------
        dp_received = latest_df[
            "DP24Hrs_Received"
        ]

        dp_exclusions = latest_df[
            "DP24Hrs_Exclusions"
        ]

        # --------------------------------
        # Percentages
        # --------------------------------
        dp_received_pct = (
            dp_received / (total_devices * 30)
        ) * 100

        dp_final_pct = (
            (dp_received + dp_exclusions)
            / (total_devices * 30)
        ) * 100

        # --------------------------------
        # Return Results
        # --------------------------------
        return {

            "profile": "DAILY_PROFILE",

            "month": latest_df["Month"],

            "total_devices": int(total_devices),

            "dp_received": int(dp_received),

            "dp_exclusions": int(dp_exclusions),

            "dp_received_pct": round(
                dp_received_pct, 2
            ),

            "dp_final_pct": round(
                dp_final_pct, 2
            )
        }

    except Exception as e:

        print(f"Daily Profile Error: {e}")

        return None

# ---------------------------------------------------
# BLOCK LOAD PROFILE SLA
# ---------------------------------------------------

# ---------------------------------------------------
# BLOCK LOAD PROFILE SLA
# ---------------------------------------------------

def calculate_block_load_sla(df):

    try:

        # --------------------------------
        # Take Latest Month Only
        # --------------------------------
        latest_df = df.iloc[0]

        # --------------------------------
        # Devices
        # --------------------------------
        total_devices = latest_df["MaxDevices"]

        # --------------------------------
        # LP8 Hrs
        # --------------------------------
        lp8_received = latest_df[
            "LP8Hrs_Received"
        ]

        lp8_exclusions = latest_df[
            "LP8Hrs_Exclusions_Blocks"
        ]

        lp8_received_pct = (
            lp8_received / total_devices
        ) * 100

        lp8_final_pct = (
            (lp8_received + lp8_exclusions)
            / total_devices
        ) * 100

        # --------------------------------
        # LP12 Hrs
        # --------------------------------
        lp12_received = latest_df[
            "LP12Hrs_Received"
        ]

        lp12_exclusions = latest_df[
            "LP12Hrs_Exclusions_Blocks"
        ]

        lp12_received_pct = (
            lp12_received / total_devices
        ) * 100

        lp12_final_pct = (
            (lp12_received + lp12_exclusions)
            / total_devices
        ) * 100

        # --------------------------------
        # Return Results
        # --------------------------------
        return {

            "profile": "BLOCK_LOAD",

            "month": latest_df["Month"],

            "total_devices": int(total_devices),

            # LP8
            "lp8_received": int(lp8_received),

            "lp8_exclusions": int(lp8_exclusions),

            "lp8_received_pct": round(
                lp8_received_pct, 2
            ),

            "lp8_final_pct": round(
                lp8_final_pct, 2
            ),

            # LP12
            "lp12_received": int(lp12_received),

            "lp12_exclusions": int(lp12_exclusions),

            "lp12_received_pct": round(
                lp12_received_pct, 2
            ),

            "lp12_final_pct": round(
                lp12_final_pct, 2
            )
        }

    except Exception as e:

        print(f"Block Load Error: {e}")

        return None

# ---------------------------------------------------
# BILLING PROFILE SLA
# ---------------------------------------------------
# ---------------------------------------------------
# BILLING PROFILE SLA
# ---------------------------------------------------

# ---------------------------------------------------
# BILLING PROFILE SLA
# ---------------------------------------------------

def calculate_billing_profile_sla(df):

    try:

        # --------------------------------
        # Take Only Latest Month Row
        # --------------------------------
        latest_df = df.iloc[0]

        # --------------------------------
        # Devices
        # --------------------------------
        total_devices = latest_df["Devices"]

        # --------------------------------
        # 72 Hrs Billing
        # --------------------------------
        bp72_received = latest_df["72 Hrs BP Received"]

        bp72_exclusions = latest_df["72 Hrs BP Exclusions"]

        bp72_received_pct = (
            bp72_received / total_devices
        ) * 100

        bp72_final_pct = (
            (bp72_received + bp72_exclusions)
            / total_devices
        ) * 100

        # --------------------------------
        # 168 Hrs Billing
        # --------------------------------
        bp168_received = latest_df["168 Hrs BP Received"]

        bp168_exclusions = latest_df["168 Hrs BP Exclusions"]

        bp168_received_pct = (
            bp168_received / total_devices
        ) * 100

        bp168_final_pct = (
            (bp168_received + bp168_exclusions)
            / total_devices
        ) * 100

        # --------------------------------
        # Return Results
        # --------------------------------
        return {

            "profile": "BILLING",

            "month": latest_df["Month"],

            "total_devices": int(total_devices),

            # 72 Hrs
            "72hrs_received": int(bp72_received),

            "72hrs_exclusions": int(bp72_exclusions),

            "72hrs_received_pct": round(
                bp72_received_pct, 2
            ),

            "72hrs_final_pct": round(
                bp72_final_pct, 2
            ),

            # 168 Hrs
            "168hrs_received": int(bp168_received),

            "168hrs_exclusions": int(bp168_exclusions),

            "168hrs_received_pct": round(
                bp168_received_pct, 2
            ),

            "168hrs_final_pct": round(
                bp168_final_pct, 2
            )
        }

    except Exception as e:

        print(f"Billing Profile Error: {e}")

        return None