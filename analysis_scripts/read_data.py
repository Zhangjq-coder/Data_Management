import pandas as pd
import os

def read_techwings_data():
    # Get the script directory
    script_dir = os.path.dirname(os.path.abspath(__file__))
    # Get the project root directory (one level up from script directory)
    project_root = os.path.dirname(script_dir)
    # Construct data file path dynamically
    data_dir = os.path.join(project_root, 'data')
    excel_file = os.path.join(data_dir, 'TechWings_Corp_Enriched_WithErrors (1).xlsx')
    
    # No need for Chinese font settings in English version
    import matplotlib.pyplot as plt
    
    print("=" * 60)
    print("TechWings Data Reading Script v1.0")
    print("=" * 60)
    
    try:
        if not os.path.exists(excel_file):
            print(f"Error: Data file not found!")
            print(f"Expected location: {excel_file}")
            print()
            print("Please confirm:")
            print("1. Is the data file in the data directory")
            print("2. Is the filename correct: TechWings_Corp_Enriched_WithErrors (1).xlsx")
            print("3. Do you have read permission for the file")
            return

        if not os.access(excel_file, os.R_OK):
            print("Error: No file read permission!")
            return

        print("Reading Excel file...")
        df = pd.read_excel(excel_file, sheet_name='Sheet1')
        
        print("\nExcel sheet names:")
        excel_file_obj = pd.ExcelFile(excel_file)
        for sheet in excel_file_obj.sheet_names:
            print(f"- {sheet}")

        print(f"\nData shape: {df.shape}")
        print(f"Total rows: {df.shape[0]}")
        print(f"Total columns: {df.shape[1]}")

        print("\nColumn names:")
        for i, col in enumerate(df.columns, 1):
            print(f"{i:2d}. {col}")

        print("\nFirst 5 rows preview:")
        print(df.head())

        print("\nData types:")
        print(df.dtypes)

        print("\nMissing values statistics:")
        missing_stats = df.isnull().sum()
        for col, count in missing_stats.items():
            if count > 0:
                percentage = (count / len(df)) * 100
                print(f"{col:<25} {count:4d} ({percentage:5.1f}%)")

        duplicate_count = len(df) - len(df.drop_duplicates())
        print(f"\nDuplicate values statistics:")
        print(f"Total rows: {len(df)}")
        print(f"Unique rows: {len(df.drop_duplicates())}")
        print(f"Duplicate rows: {duplicate_count}")
        if duplicate_count > 0:
            duplicate_percent = (duplicate_count / len(df)) * 100
            print(f"Duplicate rate: {duplicate_percent:.2f}%")

        print("\nData quality overview:")
        total_cells = df.size
        missing_cells = df.isnull().sum().sum()
        missing_percent = (missing_cells / total_cells) * 100
        print(f"Total cells: {total_cells}")
        print(f"Missing cells: {missing_cells}")
        print(f"Overall missing rate: {missing_percent:.2f}%")
        
        # Generate data summary report
        summary_file = os.path.join(data_dir, 'data_summary.txt')
        with open(summary_file, 'w', encoding='utf-8') as f:
            f.write("TechWings Data Summary Report\n")
            f.write("=" * 50 + "\n\n")
            f.write(f"Report generated at: {pd.Timestamp.now()}\n\n")
            f.write(f"Data shape: {df.shape}\n")
            f.write(f"Total rows: {df.shape[0]}\n")
            f.write(f"Total columns: {df.shape[1]}\n\n")

            f.write("Column names list:\n")
            for i, col in enumerate(df.columns, 1):
                f.write(f"{i:2d}. {col}\n")

            f.write(f"\nMissing values statistics:\n")
            f.write("-" * 40 + "\n")
            f.write(f"{'Column Name':<25} {'Missing':>8} {'Rate':>8}\n")
            f.write("-" * 40 + "\n")
            for col, count in missing_stats.items():
                percentage = (count / len(df)) * 100
                f.write(f"{col:<25} {count:8d} {percentage:8.1f}%\n")

            f.write(f"\nDuplicate values statistics:\n")
            f.write(f"Total rows: {len(df)}\n")
            f.write(f"Unique rows: {len(df.drop_duplicates())}\n")
            f.write(f"Duplicate rows: {duplicate_count}\n")
            if duplicate_count > 0:
                f.write(f"Duplicate rate: {duplicate_percent:.2f}%\n")

            f.write(f"\nData quality overview:\n")
            f.write(f"Total cells: {total_cells}\n")
            f.write(f"Missing cells: {missing_cells}\n")
            f.write(f"Overall missing rate: {missing_percent:.2f}%\n")

        print(f"\n✓ Data information successfully saved to: {summary_file}")
        print("\n" + "=" * 60)
        print("Data reading completed!")
        print("=" * 60)
        
        return df

    except FileNotFoundError:
        print(f"\n❌ Error: File not found!")
        print(f"Please check the file path: {excel_file}")
        print("\nPossible causes:")
        print("1. Data file is not in the data directory")
        print("2. File name is incorrect")
        print("3. Path contains special characters")

    except PermissionError:
        print(f"\n❌ Error: No permission to access the file!")
        print("Please run as administrator or check file permissions")

    except Exception as e:
        print(f"\n❌ Unknown error occurred: {type(e).__name__}: {e}")
        print("\nPlease try:")
        print("1. Check if the Excel file is corrupted")
        print("2. Ensure all dependencies are installed")
        print("3. Try using absolute path")
    
    return None

if __name__ == "__main__":
    read_techwings_data()