import pandas as pd
from pathlib import Path


SORT_COLUMN = "name"
DATA_FOLDER = "data"
OUTPUT_FILE = "output/cleaned_data.xlsx"


def load_excel_files(folder_path):
    files = list(Path(folder_path).glob("*.xlsx"))
    files += list(Path(folder_path).glob("*.csv"))

    if not files:
        print("[INFO] No files found.")
        return []

    dataframes = []

    for file in files:
        print(f"[INFO] Loading: {file}")

        try:
            if file.suffix == ".csv":
                df = pd.read_csv(file)
            else:
                df = pd.read_excel(file)
        except Exception as error:
            print(f"[INFO] Error reading {file}: {error}")
            continue

        if df.empty:
            print(f"[INFO] Skipped empty file: {file}")
            continue

        dataframes.append(df)

    return dataframes


def combine_dataframes(dataframes):
    combined_df = pd.concat(dataframes, ignore_index=True)

    return combined_df


def clean_data(df):
    print("[INFO] Removing duplicates...")
    df = df.drop_duplicates()

    print("[INFO] Removing empty rows...")
    df = df.dropna(how="all")

    print("[INFO] Sorting data...")
    if SORT_COLUMN in df.columns:
        print(f"[INFO] Sorting by: {SORT_COLUMN}")
        df = df.sort_values(by=SORT_COLUMN)

    return df


def save_dataframe(df, output_path):
    Path("output").mkdir(exist_ok=True)

    df.to_excel(output_path, index=False)

    print(f"[SUCCESS] Saved to: {output_path}")


def main():
    dataframes = load_excel_files(DATA_FOLDER)

    if not dataframes:
        print("[INFO] No data to process.")
        return

    combined_df = combine_dataframes(dataframes)

    cleaned_df = clean_data(combined_df)

    save_dataframe(cleaned_df, OUTPUT_FILE)


if __name__ == '__main__':
    main()














