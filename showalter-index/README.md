# Showalter Index Calculator for Excel

This Python script automates the calculation of the Showalter Index (SI), a key meteorological indicator for thunderstorm potential. It reads atmospheric data from a user-provided Excel file, calculates the SI for each row of data, and saves the results along with a plain-language interpretation to a new Excel file.

This tool is designed to process large datasets efficiently, making it ideal for climatological studies or case-by-case analysis.

*Created by [Alaa Labban](https://github.com/AlaaLabban)*

---

## Requirements

To use this script, you will need Python 3 and the following Python libraries installed:

* **`pandas`**: For reading and writing Excel files.
* **`metpy`**: For performing the complex meteorological and thermodynamic calculations.
* **`numpy`**: A dependency of `metpy` for handling numerical arrays.
* **`openpyxl`**: The engine `pandas` uses to work with modern `.xlsx` Excel files.
* **`xlrd`**: The engine `pandas` uses to work with older `.xls` Excel files.

---

## How to Use

Follow these steps to calculate the Showalter Index for your data.

### 1. Prepare Your Input Excel File

This is the most critical step. Your Excel file must be set up correctly for the script to work.

* **File Format**: Save your file as a standard Excel Workbook (`.xlsx`) or an older Excel 97-2003 Workbook (`.xls`).
* **Worksheet**: The data you want to process must be on the **first sheet** of the workbook.
* **Data Columns**: The script is hard-coded to read data from specific column positions, regardless of their headers. Please ensure your data is arranged as follows:
  * **Column O **: Temperature at 850 hPa (in degrees Celsius).
  * **Column P **: Dew Point Temperature at 850 hPa (in degrees Celsius).
  * **Column Q **: Ambient Temperature at 500 hPa (in degrees Celsius).

### 2. Run the Script

   The script will prompt you for two pieces of information:
   * **Input File Path**: Provide the full path to your prepared Excel file (e.g., `/Users/yourname/Documents/data/Book2.xlsx`).
   * **Output File Path**: Provide a name for the results file (e.g., `results.xlsx`).

### 3. Understanding the Output

The script will create a new Excel file with the name you provided. This file will contain all the data from your original file, plus two new columns:

* **`Showalter Index (SI)`**: The calculated numerical SI value for each row.
* **`Interpretation`**: A simple, text-based explanation of what the SI value means for atmospheric stability (e.g., "Stable", "Moderately unstable"). Rows where a calculation could not be performed will be marked "Calculation Error".

---

## Troubleshooting

* **Error: "File not found"**: Double-check that you have provided the correct and complete path to your input Excel file.
* **Error: "Could not find any worksheets"**: This suggests your Excel file may be corrupted or saved in an unusual format. To fix this, open the file in Excel, use `Save As` to save it as a **CSV** file, then open the new CSV file and `Save As` back to an **Excel Workbook (.xlsx)**. This cleaning process resolves most formatting issues.
* **Error: "Could not find columns O, P, and Q"**: This `IndexError` means your Excel file has fewer than 17 columns. Ensure your data is in the correct columns and that there are no empty columns before them.
* **`RuntimeWarning: invalid value encountered...`**: This is not a critical error. It simply means that one or more rows in your data contained a combination of temperature and dew point that is physically impossible or extreme. The script is designed to handle this by flagging that specific row as a "Calculation Error" in the output file and continuing with the rest of the data.
