# TODO Write the program described in the lab document.
"""
Multiplication Tables Generator
Prompts user for an input CSV file containing (rows, cols, filename) records,
generates multiplication tables as 2D lists, and writes them out to CSV files.
"""

import csv


def create_multiplication_table(rows: int, cols: int) -> list[list[int]]:
    """
    Creates a 2D list of integers representing a 1-indexed multiplication table.
    
    Args:
        rows: Number of rows in the table.
        cols: Number of columns in the table.

    Returns:
        A 2D list of integers containing the multiplication table values.
    """
    return [[(r + 1) * (c + 1) for c in range(cols)] for r in range(rows)]


def write_table_to_csv(filename: str, table: list[list[int]]) -> None:
    """
    Writes a 2D multiplication table list into a CSV file.
    
    Args:
        filename: Destination CSV file path/name.
        table: 2D list of integers.
    """
    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerows(table)


def process_input_file(filepath: str) -> None:
    """
    Reads the given CSV input file line by line and creates the specified
    multiplication tables.
    
    Args:
        filepath: Path to the input CSV file.
    """
    with open(filepath, "r", encoding="utf-8") as f:
        reader = csv.reader(f)
        for row in reader:
            if not row or len(row) < 3:
                continue

            out_filename = row[0].strip()
            num_rows = int(row[1].strip())
            num_cols = int(row[2].strip())

            # Generate table and save to CSV
            table = create_multiplication_table(num_rows, num_cols)
            write_table_to_csv(out_filename, table)


def main() -> None:
    """
    Prompts the user repeatedly for a valid input file path and processes it.
    """
    while True:
        filename = input("Enter input file name:")
        try:
            process_input_file(filename.strip())
            break
        except FileNotFoundError:
            continue


if __name__ == "__main__":
    main()
