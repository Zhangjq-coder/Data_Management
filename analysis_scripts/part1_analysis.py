import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os
import sys

def main():
    # Remove Chinese font settings as they're not needed for English
    # plt.rcParams['font.sans-serif'] = ['SimHei', 'DejaVu Sans', 'Microsoft YaHei']
    # plt.rcParams['axes.unicode_minus'] = False

    # Determine current script directory
    if getattr(sys, 'frozen', False):
        current_dir = os.path.dirname(sys.executable)
    else:
        current_dir = os.path.dirname(os.path.abspath(__file__))

    # Determine project root directory
    if os.path.basename(current_dir).lower() == 'analysis_scripts':
        project_root = os.path.dirname(current_dir)
    else:
        project_root = current_dir

    # Build data file path
    data_dir = os.path.join(project_root, 'data')
    excel_file = 'TechWings_Corp_Enriched_WithErrors (1).xlsx'
    file_path = os.path.join(data_dir, excel_file)

    print("="*60)
    print("TechWings Part I Analysis Script v1.0")
    print("="*60)
    print(f"Data file path: {file_path}")
    print()

    try:
        # Check if file exists
        if not os.path.exists(file_path):
            print(f"Error: Data file not found!")
            print(f"Expected location: {file_path}")
            return

        # Read data
        df = pd.read_excel(file_path)

        # Clean column names
        df.columns = df.columns.str.strip()
        df.columns = df.columns.str.replace(' ', '_')
        df.columns = df.columns.str.lower()

        print("Cleaned column names:")
        for col in df.columns:
            print(f"- {col}")

        # Create analysis report file
        report_dir = os.path.join(project_root, 'reports')
        os.makedirs(report_dir, exist_ok=True)
        
        report_file = os.path.join(report_dir, 'part1_analysis_report.txt')

        with open(report_file, 'w', encoding='utf-8') as f:
            f.write("PART I: LINKING DATA QUALITY ISSUES TO FINANCIAL LOSSES\n")
            f.write("="*60 + "\n\n")
            
            # 1. Missing customer data analysis
            f.write("1. MISSING CUSTOMER DATA IN SALES\n")
            f.write("-"*40 + "\n")
            
            # Identify records with missing customer data
            missing_customer_data = df[df['buyer_company_name'].isnull() | df['buyer_comapny_name'].isnull()]
            f.write(f"Records with missing customer data: {len(missing_customer_data)}\n")
            f.write(f"Percentage of total records: {len(missing_customer_data)/len(df)*100:.1f}%\n\n")
            
            # Convert Amount field to numeric type
            df['amount_numeric'] = pd.to_numeric(df['amount'], errors='coerce')
            
            # Calculate average sales amount for complete records
            complete_records = df[df['buyer_company_name'].notnull() & df['buyer_comapny_name'].notnull()]
            complete_records = complete_records[complete_records['amount_numeric'].notnull()]
            
            potential_loss = 0
            if len(complete_records) > 0:
                avg_sales_amount = complete_records['amount_numeric'].mean()
                f.write(f"Average sales amount for complete records: ${avg_sales_amount:,.2f}\n")
                
                # Calculate potential revenue loss
                potential_loss = len(missing_customer_data) * avg_sales_amount
                f.write(f"Potential revenue loss due to missing customer data: ${potential_loss:,.2f}\n")
            else:
                f.write("Warning: Insufficient complete records to calculate average sales amount\n")
            
            # 2. Duplicate product ID analysis
            f.write("\n2. DUPLICATE PRODUCT IDs IN MANUFACTURING\n")
            f.write("-"*40 + "\n")
            
            # Identify duplicate Product Codes
            duplicate_product_ids = df[df.duplicated(subset=['product_code'], keep=False)]
            f.write(f"Records with duplicate Product Codes: {len(duplicate_product_ids)}\n")
            
            # Count number of duplicate Product Codes
            product_code_counts = df['product_code'].value_counts()
            duplicate_product_codes = product_code_counts[product_code_counts > 1]
            f.write(f"Number of duplicate Product Codes: {len(duplicate_product_codes)}\n")
            
            # Calculate occurrences of each duplicate Product Code
            for code, count in duplicate_product_codes.head(10).items():
                f.write(f"  - {code}: {count} occurrences\n")
            
            # Calculate potential inventory management cost
            duplicate_cost_per_occurrence = 650
            total_duplicate_occurrences = len(duplicate_product_ids)
            duplicate_cost = total_duplicate_occurrences * duplicate_cost_per_occurrence
            f.write(f"Potential cost due to duplicate product IDs: ${duplicate_cost:,.2f}\n")
            
            # 3. Late shipment records analysis
            f.write("\n3. LATE SHIPMENT RECORDS IN LOGISTICS\n")
            f.write("-"*40 + "\n")
            
            # Convert date field
            df['date_of_payment_parsed'] = pd.to_datetime(df['date_of_payment'], errors='coerce')
            
            # Identify records with missing or inconsistent dates
            invalid_dates = df[df['date_of_payment_parsed'].isnull()]
            f.write(f"Records with missing dates: {len(invalid_dates)}\n")
            f.write(f"Percentage of total records: {len(invalid_dates)/len(df)*100:.1f}%\n")
            
            # Calculate potential late shipment cost
            late_shipment_cost_per_occurrence = 650
            late_shipment_cost = len(invalid_dates) * late_shipment_cost_per_occurrence
            f.write(f"Potential cost due to date issues: ${late_shipment_cost:,.2f}\n")
            
            # 4. Incomplete feedback analysis
            f.write("\n4. INCOMPLETE FEEDBACK IN CUSTOMER SUPPORT\n")
            f.write("-"*40 + "\n")
            
            # Identify records with missing name or feedback
            missing_feedback = df[df['name'].isnull() | df['surname'].isnull()]
            f.write(f"Records with missing name information: {len(missing_feedback)}\n")
            f.write(f"Percentage of total records: {len(missing_feedback)/len(df)*100:.1f}%\n")
            
            # Calculate customer churn cost
            churn_cost_per_customer = 650  # Assumed cost per incomplete feedback
            churn_cost = len(missing_feedback) * churn_cost_per_customer
            f.write(f"Potential customer churn cost: ${churn_cost:,.2f}\n")
            
            # Summarize all financial impacts
            f.write("\n" + "="*60 + "\n")
            f.write("FINANCIAL IMPACT SUMMARY\n")
            f.write("="*60 + "\n")
            
            total_financial_impact = 0
            if potential_loss > 0:
                f.write(f"1. Revenue loss from missing customer data: ${potential_loss:,.2f}\n")
                total_financial_impact += potential_loss
            
            f.write(f"2. Cost from duplicate product IDs: ${duplicate_cost:,.2f}\n")
            total_financial_impact += duplicate_cost
            
            f.write(f"3. Late shipment cost: ${late_shipment_cost:,.2f}\n")
            total_financial_impact += late_shipment_cost
            
            f.write(f"4. Customer churn cost: ${churn_cost:,.2f}\n")
            total_financial_impact += churn_cost
            
            f.write("\n" + "="*60 + "\n")
            f.write(f"TOTAL FINANCIAL IMPACT: ${total_financial_impact:,.2f}\n")
            f.write("="*60 + "\n")

        print(f"✓ Part I analysis report saved to {report_file}")

        # Generate visualization charts
        vis_dir = os.path.join(project_root, 'visualizations')
        os.makedirs(vis_dir, exist_ok=True)
        
        fig, axes = plt.subplots(2, 2, figsize=(15, 12))
        fig.suptitle('DATA QUALITY ISSUES FINANCIAL IMPACT ANALYSIS', fontsize=16, fontweight='bold')

        # 1. Missing customer data
        axes[0, 0].pie([len(missing_customer_data), len(df)-len(missing_customer_data)], 
                       labels=['Missing Customer Data', 'Complete Customer Data'], 
                       autopct='%1.1f%%', 
                       colors=['#ff9999','#66b3ff'])
        axes[0, 0].set_title('Missing Customer Data Distribution')

        # 2. Duplicate product IDs
        axes[0, 1].bar(['Duplicate Product IDs', 'Unique Product IDs'], 
                       [len(duplicate_product_ids), len(df)-len(duplicate_product_ids)],
                       color=['#ff6666', '#99ff99'])
        axes[0, 1].set_title('Product ID Duplication Status')
        axes[0, 1].set_ylabel('Number of Records')

        # 3. Late shipments
        axes[1, 0].pie([len(invalid_dates), len(df)-len(invalid_dates)], 
                       labels=['Missing Dates', 'Complete Dates'], 
                       autopct='%1.1f%%',
                       colors=['#ffcc99','#99ccff'])
        axes[1, 0].set_title('Shipment Date Completeness')

        # 4. Incomplete feedback
        axes[1, 1].bar(['Missing Names', 'Complete Names'], 
                       [len(missing_feedback), len(df)-len(missing_feedback)],
                       color=['#ff99cc', '#99ccff'])
        axes[1, 1].set_title('Customer Name Completeness')
        axes[1, 1].set_ylabel('Number of Records')

        plt.tight_layout()
        vis_file = os.path.join(vis_dir, 'part1_visualization.png')
        plt.savefig(vis_file, dpi=300, bbox_inches='tight')
        plt.close()

        print(f"✓ Part I visualization chart saved to {vis_file}")
        print("\n" + "="*60)
        print("Part I analysis completed!")
        print("="*60)

    except Exception as e:
        print(f"\n❌ Error occurred: {type(e).__name__}: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()