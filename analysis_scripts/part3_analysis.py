import pandas as pd
import numpy as np
import os
from datetime import datetime

# Determine current script directory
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

# Read data
df = pd.read_excel(file_path)

# Clean column names
df.columns = df.columns.str.strip()
df.columns = df.columns.str.replace(' ', '_')
df.columns = df.columns.str.lower()

# Create Part III analysis report
report_dir = os.path.join(project_root, 'reports')
report_file = os.path.join(report_dir, 'part3_analysis_report.txt')

with open(report_file, 'w', encoding='utf-8') as f:
    f.write("PART III: DATA GOVERNANCE AND DATA CATALOG\n")
    f.write("="*60 + "\n\n")
    
    # 1. Create Data Catalog for Critical Data Elements
    f.write("1. DATA CATALOG FOR CRITICAL DATA ELEMENTS\n")
    f.write("="*60 + "\n\n")
    
    # Define critical data elements
    critical_fields = [
        'paid_amount', 'country_of_payment', 'date_of_payment',
        'name', 'surname', 'employee_id', 'seller_id',
        'sold_products', 'product_code', 'units', 'amount',
        'buyer_comapny_name', 'buyer_company_name'
    ]
    
    # Create data catalog table
    f.write("Critical Data Elements Catalog:\n")
    f.write("-"*120 + "\n")
    f.write(f"{'Field Name':<20} {'Description':<30} {'Data Type':<15} {'Ownership':<15} {'Validation Rules':<25} {'Impact':<20}\n")
    f.write("-"*120 + "\n")
    
    # Define detailed information for each field
    data_catalog = [
        {
            'field': 'paid_amount',
            'description': 'Paid Amount',
            'data_type': 'Numeric',
            'ownership': 'Finance Dept',
            'validation': 'Non-negative value, correct format',
            'impact': 'Revenue calculation errors'
        },
        {
            'field': 'country_of_payment',
            'description': 'Country of Payment',
            'data_type': 'Text',
            'ownership': 'Finance Dept',
            'validation': 'Valid country name or code',
            'impact': 'Tax calculation errors'
        },
        {
            'field': 'date_of_payment',
            'description': 'Date of Payment',
            'data_type': 'Date',
            'ownership': 'Finance Dept',
            'validation': 'Valid date format',
            'impact': 'Financial reporting errors'
        },
        {
            'field': 'name',
            'description': 'Customer First Name',
            'data_type': 'Text',
            'ownership': 'Sales Dept',
            'validation': 'Not empty',
            'impact': 'Customer identification errors'
        },
        {
            'field': 'surname',
            'description': 'Customer Last Name',
            'data_type': 'Text',
            'ownership': 'Sales Dept',
            'validation': 'Not empty',
            'impact': 'Customer identification errors'
        },
        {
            'field': 'employee_id',
            'description': 'Employee ID',
            'data_type': 'Text',
            'ownership': 'HR Dept',
            'validation': 'Unique identifier',
            'impact': 'Employee performance errors'
        },
        {
            'field': 'seller_id',
            'description': 'Salesperson ID',
            'data_type': 'Text',
            'ownership': 'Sales Dept',
            'validation': 'Valid salesperson ID',
            'impact': 'Sales commission errors'
        },
        {
            'field': 'sold_products',
            'description': 'Products Sold',
            'data_type': 'Text',
            'ownership': 'Sales Dept',
            'validation': 'Valid product names',
            'impact': 'Inventory management errors'
        },
        {
            'field': 'product_code',
            'description': 'Product Code',
            'data_type': 'Text',
            'ownership': 'Manufacturing Dept',
            'validation': 'Unique product code',
            'impact': 'Production planning errors'
        },
        {
            'field': 'units',
            'description': 'Quantity Sold',
            'data_type': 'Numeric',
            'ownership': 'Sales Dept',
            'validation': 'Positive integer',
            'impact': 'Inventory calculation errors'
        },
        {
            'field': 'amount',
            'description': 'Sales Amount',
            'data_type': 'Numeric',
            'ownership': 'Finance Dept',
            'validation': 'Non-negative value',
            'impact': 'Revenue calculation errors'
        },
        {
            'field': 'buyer_comapny_name',
            'description': 'Buyer Company Name (misspelled)',
            'data_type': 'Text',
            'ownership': 'Sales Dept',
            'validation': 'Not empty, correct spelling',
            'impact': 'Customer identification errors'
        },
        {
            'field': 'buyer_company_name',
            'description': 'Buyer Company Name (correct)',
            'data_type': 'Text',
            'ownership': 'Sales Dept',
            'validation': 'Not empty',
            'impact': 'Customer identification errors'
        }
    ]
    
    # Write data catalog information
    for entry in data_catalog:
        f.write(f"{entry['field']:<20} {entry['description']:<30} {entry['data_type']:<15} {entry['ownership']:<15} {entry['validation']:<25} {entry['impact']:<20}\n")
    
    f.write("-"*120 + "\n\n")
    
    # 2. Data Governance Framework Recommendations
    f.write("2. DATA GOVERNANCE FRAMEWORK RECOMMENDATIONS\n")
    f.write("="*60 + "\n\n")
    
    # Data governance principles
    f.write("Data Governance Principles:\n")
    f.write("-"*60 + "\n")
    f.write("1. Data Quality First - Ensure data accuracy, completeness, and consistency\n")
    f.write("2. Clear Data Ownership - Each data element has a clear responsible person\n")
    f.write("3. Data Security and Compliance - Protect sensitive data and comply with regulations\n")
    f.write("4. Data Accessibility - Authorized users can easily access required data\n")
    f.write("5. Data Transparency - Data sources, processing, and usage are transparent\n")
    f.write("\n")
    
    # Data governance organizational structure
    f.write("Data Governance Organizational Structure:\n")
    f.write("-"*60 + "\n")
    f.write("* Data Governance Committee - Responsible for setting data governance strategies and standards\n")
    f.write("* Data Quality Team - Responsible for monitoring and improving data quality\n")
    f.write("* Data Owners - Department heads responsible for their department's data quality\n")
    f.write("* Data Stewards - Responsible for daily data management and maintenance\n")
    f.write("\n")
    
    # Data governance processes
    f.write("Data Governance Processes:\n")
    f.write("-"*60 + "\n")
    f.write("1. Data Collection - Ensure standardized and accurate data collection processes\n")
    f.write("2. Data Validation - Apply validation rules to check data quality\n")
    f.write("3. Data Cleansing - Identify and correct data errors\n")
    f.write("4. Data Integration - Integrate data from different sources\n")
    f.write("5. Data Monitoring - Continuously monitor data quality metrics\n")
    f.write("6. Data Reporting - Regularly generate data quality reports\n")
    f.write("\n")
    
    # 3. Data Quality Improvement Plan
    f.write("3. DATA QUALITY IMPROVEMENT PLAN\n")
    f.write("="*60 + "\n\n")
    
    # Issue priority ranking
    f.write("Data Quality Issue Priority Ranking:\n")
    f.write("-"*60 + "\n")
    
    # Calculate quality scores for each field
    field_quality_scores = {}
    for field in critical_fields:
        if field in df.columns:
            # Calculate completeness score (100% - missing rate)
            completeness = (1 - df[field].isnull().sum() / len(df)) * 100
            
            # Calculate accuracy score
            if pd.api.types.is_numeric_dtype(df[field]):
                # Simple outlier detection: outside mean ± 3 standard deviations
                mean_val = df[field].mean()
                std_val = df[field].std()
                outliers = df[(df[field] < mean_val - 3*std_val) | (df[field] > mean_val + 3*std_val)]
                accuracy = (1 - len(outliers) / len(df)) * 100 if len(df) > 0 else 0
            else:
                # For text fields, check for empty values or abnormal formats
                invalid = df[field].isnull() | (df[field].astype(str).str.strip() == '')
                accuracy = (1 - invalid.sum() / len(df)) * 100 if len(df) > 0 else 0
            
            # Calculate consistency score (check for duplicates)
            duplicates = df[field].duplicated(keep=False)
            consistency = (1 - duplicates.sum() / len(df)) * 100 if len(df) > 0 else 0
            
            # Overall score
            field_quality_scores[field] = {
                'completeness': completeness,
                'accuracy': accuracy,
                'consistency': consistency,
                'overall': (completeness + accuracy + consistency) / 3
            }
    
    # Sort by overall score (ascending, lower scores indicate more serious issues)
    sorted_fields = sorted(field_quality_scores.items(), key=lambda x: x[1]['overall'])
    
    f.write("Priority | Field Name | Completeness | Accuracy | Consistency | Overall Score\n")
    f.write("-"*60 + "\n")
    
    for i, (field, scores) in enumerate(sorted_fields, 1):
        f.write(f"{i:<6} | {field:<10} | {scores['completeness']:.1f}% | {scores['accuracy']:.1f}% | {scores['consistency']:.1f}% | {scores['overall']:.1f}%\n")
    
    f.write("\n")
    
    # Improvement plan
    f.write("Improvement Plan:\n")
    f.write("-"*60 + "\n")
    
    improvement_plan = [
        {
            'priority': 'High',
            'issue': 'buyer_comapny_name misspelling',
            'description': 'Field name misspelling causes data dispersion',
            'action': 'Merge data from buyer_comapny_name to buyer_company_name, then delete the incorrect field',
            'owner': 'Sales Dept',
            'timeline': '1 month'
        },
        {
            'priority': 'High',
            'issue': 'date_of_payment format inconsistency',
            'description': 'Inconsistent date formats prevent proper parsing',
            'action': 'Standardize date format and add input validation',
            'owner': 'Finance Dept',
            'timeline': '1 month'
        },
        {
            'priority': 'Medium',
            'issue': 'amount and paid_amount inconsistency',
            'description': 'Discrepancies between the two amount fields',
            'action': 'Investigate causes of discrepancies and establish data synchronization mechanism',
            'owner': 'Finance Dept',
            'timeline': '2 months'
        },
        {
            'priority': 'Medium',
            'issue': 'product_code duplicates',
            'description': 'Duplicate product codes affect inventory management',
            'action': 'Implement product code uniqueness validation',
            'owner': 'Manufacturing Dept',
            'timeline': '2 months'
        },
        {
            'priority': 'Low',
            'issue': 'Missing values in some fields',
            'description': 'Missing values in name, surname, and other fields',
            'action': 'Improve data collection processes and add mandatory field validation',
            'owner': 'Sales Dept',
            'timeline': '3 months'
        }
    ]
    
    f.write("Priority | Issue Description | Action Plan | Owner | Timeline\n")
    f.write("-"*60 + "\n")
    
    for plan in improvement_plan:
        f.write(f"{plan['priority']:<6} | {plan['issue']:<20} | {plan['action']:<20} | {plan['owner']:<10} | {plan['timeline']:<6}\n")
    
    f.write("\n")
    
    # 4. Data Quality Monitoring Mechanism
    f.write("4. DATA QUALITY MONITORING MECHANISM\n")
    f.write("="*60 + "\n\n")
    
    f.write("Monitoring Metrics:\n")
    f.write("-"*60 + "\n")
    f.write("1. Data Completeness - Non-null rate for each field\n")
    f.write("2. Data Accuracy - Outlier ratio, format error ratio\n")
    f.write("3. Data Consistency - Duplicate record ratio, inter-field consistency\n")
    f.write("4. Data Timeliness - Data update frequency, latency time\n")
    f.write("\n")
    
    f.write("Monitoring Tools:\n")
    f.write("-"*60 + "\n")
    f.write("* Automated data quality check scripts\n")
    f.write("* Data quality dashboard\n")
    f.write("* Anomaly detection system\n")
    f.write("\n")
    
    f.write("Reporting Mechanism:\n")
    f.write("-"*60 + "\n")
    f.write("* Daily: Automated data quality checks\n")
    f.write("* Weekly: Departmental data quality reports\n")
    f.write("* Monthly: Company-wide data quality reports\n")
    f.write("* Quarterly: Data quality improvement assessments\n")

# Generate Data Catalog Excel file
governance_dir = os.path.join(project_root, 'governance_docs')
data_catalog_path = os.path.join(governance_dir, 'data_catalog.xlsx')

# Create Data Catalog DataFrame
data_catalog_df = pd.DataFrame(data_catalog)

try:
    data_catalog_df.to_excel(data_catalog_path, index=False, sheet_name='Data Catalog')
    print(f"Data catalog saved to {data_catalog_path}")
except Exception as e:
    print(f"Failed to generate data catalog Excel file: {e}")

# Generate Data Governance Plan Markdown file
data_governance_plan_path = os.path.join(governance_dir, 'data_governance_plan.md')

try:
    with open(data_governance_plan_path, 'w', encoding='utf-8') as f:
        f.write("# TechWings Data Governance Plan\n\n")
        f.write("## 1. Data Governance Principles\n\n")
        f.write("- **Data Quality First** - Ensure data accuracy, completeness, and consistency\n")
        f.write("- **Clear Data Ownership** - Each data element has a clear responsible person\n")
        f.write("- **Data Security and Compliance** - Protect sensitive data and comply with regulations\n")
        f.write("- **Data Accessibility** - Authorized users can easily access required data\n")
        f.write("- **Data Transparency** - Data sources, processing, and usage are transparent\n\n")
        
        f.write("## 2. Data Governance Organizational Structure\n\n")
        f.write("### Data Governance Committee\n")
        f.write("- Responsible for setting data governance strategies and standards\n")
        f.write("- Composed of senior managers from each department\n\n")
        
        f.write("### Data Quality Team\n")
        f.write("- Responsible for monitoring and improving data quality\n")
        f.write("- Perform data quality checks and cleansing\n\n")
        
        f.write("### Data Owners\n")
        f.write("- Department heads\n")
        f.write("- Responsible for the quality and completeness of their department's data\n\n")
        
        f.write("### Data Stewards\n")
        f.write("- Responsible for daily data management and maintenance\n")
        f.write("- Ensure data complies with governance standards\n\n")
        
        f.write("## 3. Data Governance Processes\n\n")
        f.write("1. **Data Collection** - Ensure standardized and accurate data collection processes\n")
        f.write("2. **Data Validation** - Apply validation rules to check data quality\n")
        f.write("3. **Data Cleansing** - Identify and correct data errors\n")
        f.write("4. **Data Integration** - Integrate data from different sources\n")
        f.write("5. **Data Monitoring** - Continuously monitor data quality metrics\n")
        f.write("6. **Data Reporting** - Regularly generate data quality reports\n\n")
        
        f.write("## 4. Data Quality Improvement Plan\n\n")
        f.write("### High Priority Issues\n")
        f.write("| Issue Description | Action Plan | Owner | Timeline |\n")
        f.write("|------------------|-------------|-------|----------|\n")
        
        for plan in improvement_plan:
            if plan['priority'] == 'High':
                f.write(f"| {plan['issue']} | {plan['action']} | {plan['owner']} | {plan['timeline']} |\n")
        
        f.write("\n### Medium Priority Issues\n")
        f.write("| Issue Description | Action Plan | Owner | Timeline |\n")
        f.write("|------------------|-------------|-------|----------|\n")
        
        for plan in improvement_plan:
            if plan['priority'] == 'Medium':
                f.write(f"| {plan['issue']} | {plan['action']} | {plan['owner']} | {plan['timeline']} |\n")
        
        f.write("\n### Low Priority Issues\n")
        f.write("| Issue Description | Action Plan | Owner | Timeline |\n")
        f.write("|------------------|-------------|-------|----------|\n")
        
        for plan in improvement_plan:
            if plan['priority'] == 'Low':
                f.write(f"| {plan['issue']} | {plan['action']} | {plan['owner']} | {plan['timeline']} |\n")
        
        f.write("\n## 5. Data Quality Monitoring Mechanism\n\n")
        f.write("### Monitoring Metrics\n")
        f.write("- **Data Completeness** - Non-null rate for each field\n")
        f.write("- **Data Accuracy** - Outlier ratio, format error ratio\n")
        f.write("- **Data Consistency** - Duplicate record ratio, inter-field consistency\n")
        f.write("- **Data Timeliness** - Data update frequency, latency time\n\n")
        
        f.write("### Monitoring Tools\n")
        f.write("- Automated data quality check scripts\n")
        f.write("- Data quality dashboard\n")
        f.write("- Anomaly detection system\n\n")
        
        f.write("### Reporting Mechanism\n")
        f.write("- **Daily**: Automated data quality checks\n")
        f.write("- **Weekly**: Departmental data quality reports\n")
        f.write("- **Monthly**: Company-wide data quality reports\n")
        f.write("- **Quarterly**: Data quality improvement assessments\n")
    
    print(f"Data governance plan saved to {data_governance_plan_path}")
except Exception as e:
    print(f"Failed to generate data governance plan Markdown file: {e}")

print(f"Part III analysis report saved to {report_file}")