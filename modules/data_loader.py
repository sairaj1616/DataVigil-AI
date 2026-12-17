
import pandas as pd
from pathlib import Path


def load_dataset(uploaded_file):
    """
    Load an uploaded CSV or Excel file into a Pandas DataFrame.

    Parameters:
        uploaded_file: Streamlit UploadedFile object

    Returns:
        pandas.DataFrame
    """

    if uploaded_file is None:
        raise ValueError("No file was uploaded.")

    file_name = uploaded_file.name
    file_extension = Path(file_name).suffix.lower()

    try:
        uploaded_file.seek(0)

        if file_extension == ".csv":
            encodings = ["utf-8", "utf-8-sig", "latin1"]
            last_error = None

            for encoding in encodings:
                try:
                    uploaded_file.seek(0)
                    df = pd.read_csv(
                        uploaded_file,
                        encoding=encoding
                    )
                    break
                except UnicodeDecodeError as error:
                    last_error = error
            else:
                raise ValueError(
                    f"Unable to decode CSV file: {last_error}"
                )

        elif file_extension == ".xlsx":
            df = pd.read_excel(
                uploaded_file,
                engine="openpyxl"
            )

        elif file_extension == ".xls":
            df = pd.read_excel(
                uploaded_file,
                engine="xlrd"
            )

        else:
            raise ValueError(
                "Unsupported file format. "
                "Please upload CSV, XLSX or XLS files."
            )

        if df.empty:
            raise ValueError("The uploaded dataset is empty.")

        # Remove leading and trailing spaces from column names
        df.columns = [
            str(column).strip()
            for column in df.columns
        ]

        return df

    except ValueError:
        raise

    except Exception as error:
        raise ValueError(
            f"Error loading {file_name}: {error}"
        ) from error
