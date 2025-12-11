import pandas as pd
import os

def check_columns():
    # Get the script directory
    script_dir = os.path.dirname(os.path.abspath(__file__))
    # Get the project root directory (one level up from script directory)
    project_root = os.path.dirname(script_dir)
    # Construct data file path dynamically
    data_file = os.path.join(project_root, 'data', 'TechWings_Corp_Enriched_WithErrors (1).xlsx')
    
    try:
        df = pd.read_excel(data_file)
        
        print("=" * 60)
        print("TechWings Column Analysis Script")
        print("=" * 60)
        
        print("\nList of all columns:")
        for i, col in enumerate(df.columns, 1):
            print(f"{i:2d}. {col}")
        
        print(f"\nData shape: {df.shape}")
        print(f"Number of rows: {df.shape[0]}")
        print(f"Number of columns: {df.shape[1]}")
        
        print("\n" + "=" * 30)
        print("Name Columns Analysis")
        print("=" * 30)
        
        name_columns = [col for col in df.columns if 'Name' in col or 'name' in col]
        print(f"\nFound {len(name_columns)} Name-related columns:")
        for col in name_columns:
            print(f"- {col}")
            
        for col in name_columns:
            print(f"\nColumn: {col}")
            print(f"  Non-null values: {df[col].count()}")
            print(f"  Null values: {df[col].isnull().sum()}")
            print(f"  Unique values: {df[col].nunique()}")
            
            if df[col].dtype == 'object':
                sample_values = df[col].dropna().unique()[:5]
                print(f"  Sample values: {sample_values}")
        
        print("\n" + "=" * 60)
        print("Analysis completed!")
        print("=" * 60)
        
    except FileNotFoundError:
        print(f"Error: Data file not found at {data_file}")
    except Exception as e:
        print(f"Error during analysis: {type(e).__name__}: {e}")

if __name__ == "__main__":
    check_columns()