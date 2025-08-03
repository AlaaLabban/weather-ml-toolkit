# Showalter Index (SI) Calculator for Excel Files
#
# This script reads atmospheric data from an Excel file, calculates the
# Showalter Index for each row, and saves the results to a new Excel file.
#
# Required libraries: metpy, numpy, pandas, openpyxl, xlrd

import numpy as np
import pandas as pd
from metpy.units import units
import metpy.calc as mpcalc
import os  # Import the os module to handle file paths


def get_si_interpretation(si_value):
    """Provides a text interpretation for a given SI value."""
    if si_value is None or pd.isna(si_value):
        return "Calculation Error"
    if si_value > 2:
        return "Stable. Thunderstorms unlikely."
    elif si_value > 0:
        return "Marginally unstable. T-storms possible with strong lift."
    elif si_value > -3:
        return "Moderately unstable. Thunderstorms probable."
    else:
        return "Very unstable. Good potential for strong thunderstorms."


def calculate_showalter_index(temp_850, dewp_850, temp_500):
    """
    Calculates the Showalter Index (SI) from atmospheric data.
    Returns the SI value or np.nan if data is invalid.
    """
    # Check if any input data is missing or not a number
    if pd.isna(temp_850) or pd.isna(dewp_850) or pd.isna(temp_500):
        return np.nan

    try:
        # Assign units to the data for the metpy calculation
        pressure_levels = np.array([850, 500]) * units.hPa
        temperature_at_850 = temp_850 * units.degC
        dewpoint_at_850 = dewp_850 * units.degC
        ambient_temp_at_500 = temp_500 * units.degC

        # Lift the parcel from 850 hPa
        lifted_parcel_profile = mpcalc.parcel_profile(pressure_levels, temperature_at_850, dewpoint_at_850)
        parcel_temp_at_500 = lifted_parcel_profile[1]

        # Calculate the Showalter Index
        showalter_index = ambient_temp_at_500 - parcel_temp_at_500

        return showalter_index.to('delta_degC').magnitude

    except Exception:
        # If any error occurs during the complex calculation, return NaN
        return np.nan


def main():
    """Main function to run the script."""
    print("--- Showalter Index Calculator for Excel ---")

    # Get input and output file paths from the user
    input_file = input("Enter the path to your input Excel file (e.g., data.xlsx): ")
    output_path_input = input("Enter the path for the output file or folder (e.g., results.xlsx): ")

    try:
        # --- Improved Input Path Handling ---
        if os.path.isdir(input_file):
            print(f"\nError: The input path '{input_file}' is a directory, not a file.")
            print("Please provide the full path to an Excel file (e.g., /path/to/your/data.xlsx).")
            return

        # --- Improved Output Path Handling ---
        if os.path.isdir(output_path_input):
            print(f"'{output_path_input}' is a directory. Saving results as 'results.xlsx' inside it.")
            output_file = os.path.join(output_path_input, 'results.xlsx')
        else:
            output_file = output_path_input

        if not output_file.lower().endswith('.xlsx'):
            output_file += '.xlsx'

        # --- FIX: Check for worksheets before reading ---
        print(f"\nChecking for worksheets in '{input_file}'...")
        excel_file = pd.ExcelFile(input_file)
        if not excel_file.sheet_names:
            print(f"\nError: Could not find any worksheets in the Excel file '{input_file}'.")
            print("The file may be empty, corrupted, or saved in an unsupported format.")
            return

        # Read the first sheet of the Excel file
        print(f"Reading data from the first sheet ('{excel_file.sheet_names[0]}')...")
        df = pd.read_excel(excel_file, sheet_name=0)
        print("File read successfully.")

        # Create an empty list to store the results
        si_results = []

        print(f"Calculating Showalter Index for {len(df)} rows...")

        # Loop through each row of the DataFrame
        for index, row in df.iterrows():
            # --- Get data by column position (O=14, P=15, Q=16) ---
            t850 = row.iloc[14]
            td850 = row.iloc[15]
            t500 = row.iloc[16]

            # Calculate the SI and add it to our results list
            si_value = calculate_showalter_index(t850, td850, t500)
            si_results.append(si_value)

        print("Calculations complete.")

        # Add the results as new columns to the original DataFrame
        df['Showalter Index (SI)'] = si_results
        df['Interpretation'] = df['Showalter Index (SI)'].apply(get_si_interpretation)

        # Round the SI value for cleaner output
        df['Showalter Index (SI)'] = df['Showalter Index (SI)'].round(2)

        # Save the updated DataFrame to a new Excel file
        print(f"Saving results to '{output_file}'...")
        df.to_excel(output_file, index=False)
        print("\nSuccess! Your file has been created.")

    except ImportError as e:
        if "Missing optional dependency 'xlrd'" in str(e):
            print("\nError: Missing required library to read '.xls' files.")
            print("Please install it by running this command in your terminal:")
            print("pip install xlrd")
        else:
            print(f"\nAn import error occurred: {e}")

    except FileNotFoundError:
        print(f"\nError: The file '{input_file}' was not found. Please check the path and try again.")
    except IndexError:
        print("\nError: Could not find columns O, P, and Q. Please ensure your Excel file has at least 17 columns.")
    except Exception as e:
        print(f"\nAn unexpected error occurred: {e}")


# Run the main function when the script is executed
if __name__ == "__main__":
    main()
