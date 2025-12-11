import pandas as pd
import os
import difflib

def check_column_details():
    # Get the script directory
    script_dir = os.path.dirname(os.path.abspath(__file__))
    # Get the project root directory (one level up from script directory)
    project_root = os.path.dirname(script_dir)
    # Construct data file path dynamically
    data_file = os.path.join(project_root, 'data', 'TechWings_Corp_Enriched_WithErrors (1).xlsx')
    
    try:
        df = pd.read_excel(data_file)
        
        print("=" * 60)
        print("TechWings Column Details Analysis")
        print("=" * 60)
        
        print("\nDetailed Column Information:")
        print("-" * 70)
        print(f"{'No.':<4} {'Column Name':<30} {'Length':<8} {'Type':<12} {'ASCII':<6} {'Clean Name':<20}")
        print("-" * 70)
        
        for i, col in enumerate(df.columns, 1):
            length = len(col)
            col_type = str(df[col].dtype)
            is_ascii = all(ord(c) < 128 for c in col)
            clean_name = col.strip().replace(' ', '_').lower()
            
            print(f"{i:<4} {col:<30} {length:<8} {col_type:<12} {'Yes' if is_ascii else 'No':<6} {clean_name:<20}")
        
        print("\n" + "=" * 30)
        print("Similar Columns Check")
        print("=" * 30)
        
        print("\nSearching for potentially similar columns...")
        similar_pairs = []
        
        for i, col1 in enumerate(df.columns):
            for j, col2 in enumerate(df.columns[i+1:], i+1):
                similarity = difflib.SequenceMatcher(None, col1.lower(), col2.lower()).ratio()
                if similarity > 0.75 and similarity < 1.0:
                    similar_pairs.append((col1, col2, similarity))
        
        if similar_pairs:
            print(f"\nFound {len(similar_pairs)} pairs of potentially similar columns:")
            for col1, col2, similarity in similar_pairs:
                print(f"- '{col1}' and '{col2}' (similarity: {similarity:.2f})")
        else:
            print("\nNo potentially similar columns found.")
        
        print("\n" + "=" * 60)
        print("Analysis completed!")
        print("=" * 60)
        
    except FileNotFoundError:
        print(f"Error: Data file not found at {data_file}")
    except Exception as e:
        print(f"Error during analysis: {type(e).__name__}: {e}")

if __name__ == "__main__":
    check_column_details()