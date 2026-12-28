"""
Module: CSV Reader

Purpose:
This module handles reading CSV files from different
file locations for the Universal ELT Pipeline.
"""

from pathlib import Path
import pandas as pd


def read_csv_file(file_path: str | Path) -> pd.DataFrame:
    """
    Read a CSV file from the given file path.

    Args:
        file_path: Location of the CSV file.

    Returns:
        A Pandas DataFrame containing the CSV data.

    Raises:
        FileNotFoundError: If the CSV file does not exist.
        ValueError: If the file is not a CSV or contains no records.
        PermissionError: If the file cannot be accessed.
    """

    # Convert the given path into a Path object
    file_path = Path(file_path)

    # Check whether the file exists
    if not file_path.is_file():
        raise FileNotFoundError(f"CSV file not found: {file_path}")

    # Check whether the file has a CSV extension
    if file_path.suffix.lower() != ".csv":
        raise ValueError("Invalid file format. Please provide a CSV file.")

    try:
        # Read the CSV file using Pandas
        dataframe = pd.read_csv(file_path)

        # Check whether the CSV contains any records
        if dataframe.empty:
            raise ValueError("The CSV file contains no records.")

        return dataframe

    except pd.errors.EmptyDataError as error:
        raise ValueError("The CSV file is completely empty.") from error

    except pd.errors.ParserError as error:
        raise ValueError("Unable to parse the CSV file. Check its structure.") from error

    except UnicodeDecodeError as error:
        raise ValueError("Unable to decode the CSV file. Check its encoding.") from error


def get_csv_info(dataframe: pd.DataFrame) -> dict:
    """
    Generate basic information about the extracted CSV data.

    Args:
        dataframe: Extracted CSV data.

    Returns:
        Dictionary containing extraction information.
    """

    return {
        "total_records": len(dataframe),
        "total_columns": len(dataframe.columns),
        "column_names": list(dataframe.columns)
    }