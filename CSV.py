import argparse
import pandas as pd
import logging
from datetime import datetime
import sys

logging.basicConfig(
    level=logging.INFO,
    format="[*] %(levelname)s: %(message)s"
)

def convert_csv_to_excel(input_file, output_file, clean=True):
    try:
        logging.info("Reading CSV file...")
        df = pd.read_csv(input_file)

        if clean:
            logging.info("Normalizing & cleaning data...")

            # Handle missing values
            df.fillna("N/A", inplace=True)

            # Normalize column names
            df.columns = [c.strip().title() for c in df.columns]

            # Parse date columns (auto-detect)
            for col in df.columns:
                try:
                    df[col] = pd.to_datetime(df[col])
                except:
                    pass  # Ignore non-date columns

        logging.info("Exporting to Excel...")
        df.to_excel(output_file, index=False)

        logging.info(f"✔ Conversion successful → {output_file}")

    except FileNotFoundError:
        logging.error("❌ CSV file not found. Provide a valid input path.")
    except pd.errors.EmptyDataError:
        logging.error("❌ CSV file is empty.")
    except Exception as e:
        logging.error(f"❌ Error: {e}")
        sys.exit(1)



if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="CSV → Excel Converter (with cleaning, date parsing, logging)"
    )

    parser.add_argument("--input", "-i", required=True, help="Path to input CSV file")
    parser.add_argument("--output", "-o", required=True, help="Path for output XLSX file")

    parser.add_argument(
        "--clean",
        action="store_true",
        help="Enable data cleanup (fill missing values, rename columns, parse dates)"
    )

    args = parser.parse_args()

    convert_csv_to_excel(args.input, args.output, clean=args.clean)
