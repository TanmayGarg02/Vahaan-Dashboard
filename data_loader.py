# data_loader.py
import pandas as pd
import glob
import os

def load_data(path_pattern: str) -> pd.DataFrame:
    all_files = glob.glob(path_pattern)
    df_list = []

    for file in all_files:
        df = pd.read_csv(file)

        # 🔹 Ensure consistent column names
        df.columns = df.columns.str.strip()

        # 🔹 Extract year from filename (e.g., manufacturers_2w_2024.csv → 2024)
        year = os.path.basename(file).split("_")[-1].split(".")[0]
        df["Year"] = int(year)

        # 🔹 If "S No" missing, create one
        if "S No" not in df.columns:
            df["S No"] = range(1, len(df) + 1)

        # 🔹 Reshape into long format
        id_vars = [col for col in ["S No", "Manufacturer", "Year"] if col in df.columns]

        df_long = df.melt(
            id_vars=id_vars,
            var_name="Vehicle_Type",
            value_name="Registrations"
        )

        df_list.append(df_long)

    final_df = pd.concat(df_list, ignore_index=True)

    # 🔹 Clean Registrations
    final_df["Registrations"] = pd.to_numeric(final_df["Registrations"], errors="coerce").fillna(0).astype(int)

    return final_df
