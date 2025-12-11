import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os
from datetime import datetime

# Set English font (no need for Chinese font when presenting to foreign teachers)
plt.rcParams['font.sans-serif'] = ['DejaVu Sans', 'Arial', 'Helvetica']
plt.rcParams['axes.unicode_minus'] = False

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

# Create Part II analysis report
report_dir = os.path.join(project_root, 'reports')
report_file = os.path.join(report_dir, 'part2_analysis_report.txt')

with open(report_file, 'w', encoding='utf-8') as f:
    f.write("PART II: DEFINING FINANCIAL KPIs AND CREATING DASHBOARD\n")
    f.write("="*60 + "\n\n")
    
    # 1. Define Financial KPIs
    f.write("1. FINANCIAL KPIs DEFINITION\n")
    f.write("-"*40 + "\n")
    
    # Convert Amount field to numeric type
    df['amount_numeric'] = pd.to_numeric(df['amount'], errors='coerce')
    
    # Convert date field
    df['date_of_payment_parsed'] = pd.to_datetime(df['date_of_payment'], errors='coerce')
    
    # Calculate key KPIs
    total_records = len(df)
    valid_records = len(df[df['amount_numeric'].notnull() & df['date_of_payment_parsed'].notnull()])
    data_completeness = valid_records / total_records * 100
    
    f.write(f"Total Records: {total_records}\n")
    f.write(f"Valid Records: {valid_records}\n")
    f.write(f"Data Completeness: {data_completeness:.1f}%\n\n")
    
    # Department-wise analysis
    f.write("Department-wise Financial Loss Analysis:\n")
    f.write("-"*30 + "\n")
    
    # Sales department loss
    missing_customer_data = df[df['buyer_company_name'].isnull() | df['buyer_comapny_name'].isnull()]
    sales_loss = len(missing_customer_data) * df['amount_numeric'].mean()
    
    # Manufacturing department loss
    duplicate_product_ids = df[df.duplicated(subset=['product_code'], keep=False)]
    manufacturing_loss = len(duplicate_product_ids) * 650
    
    # Logistics department loss
    invalid_dates = df[df['date_of_payment_parsed'].isnull()]
    logistics_loss = len(invalid_dates) * 650
    
    # Customer support department loss
    missing_feedback = df[df['name'].isnull() | df['surname'].isnull()]
    support_loss = len(missing_feedback) * 650
    
    f.write(f"Sales Department: ${sales_loss:,.2f}\n")
    f.write(f"Manufacturing Department: ${manufacturing_loss:,.2f}\n")
    f.write(f"Logistics Department: ${logistics_loss:,.2f}\n")
    f.write(f"Customer Support Department: ${support_loss:,.2f}\n\n")
    
    # Data quality metrics
    f.write("Data Quality Metrics:\n")
    f.write("-"*30 + "\n")
    
    # Completeness metrics
    completeness_by_column = {}
    for col in df.columns:
        missing = df[col].isnull().sum()
        completeness = (total_records - missing) / total_records * 100
        completeness_by_column[col] = completeness
    
    f.write("Field Completeness:\n")
    for col, comp in sorted(completeness_by_column.items(), key=lambda x: x[1]):
        f.write(f"  - {col}: {comp:.1f}%\n")
    
    # Duplicate rate
    duplicate_rate = (len(df) - len(df.drop_duplicates())) / len(df) * 100
    f.write(f"\nDuplicate Record Rate: {duplicate_rate:.1f}%\n")
    
    # Date consistency
    date_consistency = (total_records - len(invalid_dates)) / total_records * 100
    f.write(f"Date Field Consistency: {date_consistency:.1f}%\n")

print(f"Part II analysis report saved to {report_file}")

# Generate dashboard visualization
fig, axes = plt.subplots(2, 2, figsize=(16, 12))
fig.suptitle('DATA QUALITY DASHBOARD', fontsize=18, fontweight='bold')

# 1. Department-wise financial loss
departments = ['Sales', 'Manufacturing', 'Logistics', 'Customer Support']
losses = [sales_loss, manufacturing_loss, logistics_loss, support_loss]
colors = ['#ff6b6b', '#4ecdc4', '#45b7d1', '#96ceb4']

axes[0, 0].bar(departments, losses, color=colors)
axes[0, 0].set_title('Financial Loss by Department', fontsize=14, fontweight='bold')
axes[0, 0].set_ylabel('Loss Amount ($)')
axes[0, 0].tick_params(axis='x', rotation=45)

# Add value labels on top of bars
for i, v in enumerate(losses):
    axes[0, 0].text(i, v + max(losses)*0.01, f'${v:,.0f}', ha='center', va='bottom')

# 2. Data quality metrics
quality_metrics = ['Data Completeness', 'Duplicate Rate', 'Date Consistency']
quality_values = [data_completeness, duplicate_rate, date_consistency]
colors_quality = ['#95e1d3', '#f38181', '#fce38a']

bars = axes[0, 1].bar(quality_metrics, quality_values, color=colors_quality)
axes[0, 1].set_title('Key Data Quality Metrics', fontsize=14, fontweight='bold')
axes[0, 1].set_ylabel('Percentage (%)')
axes[0, 1].set_ylim(0, 100)

# Add value labels
for bar, value in zip(bars, quality_values):
    axes[0, 1].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1, 
                    f'{value:.1f}%', ha='center', va='bottom')

# 3. Field completeness ranking (top 10)
top_fields = sorted(completeness_by_column.items(), key=lambda x: x[1], reverse=True)[:10]
field_names = [f[0] for f in top_fields]
field_completeness = [f[1] for f in top_fields]

axes[1, 0].barh(range(len(field_names)), field_completeness, color='#74b9ff')
axes[1, 0].set_yticks(range(len(field_names)))
axes[1, 0].set_yticklabels(field_names)
axes[1, 0].set_title('Field Completeness Ranking (Top 10)', fontsize=14, fontweight='bold')
axes[1, 0].set_xlabel('Completeness (%)')
axes[1, 0].set_xlim(0, 100)

# 4. Financial impact distribution
labels = ['Sales Loss', 'Manufacturing Loss', 'Logistics Loss', 'Support Loss']
sizes = [sales_loss, manufacturing_loss, logistics_loss, support_loss]
colors_pie = ['#fd79a8', '#fdcb6e', '#00b894', '#0984e3']

wedges, texts, autotexts = axes[1, 1].pie(sizes, labels=labels, colors=colors_pie, 
                                          autopct='%1.1f%%', startangle=90)
axes[1, 1].set_title('Financial Impact Distribution', fontsize=14, fontweight='bold')

# Beautify pie chart text
for autotext in autotexts:
    autotext.set_color('white')
    autotext.set_fontweight('bold')

plt.tight_layout()

# Save dashboard
visualization_dir = os.path.join(project_root, 'visualizations')
dashboard_path = os.path.join(visualization_dir, 'part2_dashboard.png')
plt.savefig(dashboard_path, dpi=300, bbox_inches='tight')
plt.close()

print(f"Part II dashboard saved to {dashboard_path}")

# Generate time trend analysis
if 'date_of_payment_parsed' in df.columns and df['date_of_payment_parsed'].notnull().any():
    # Group by month
    df['month'] = df['date_of_payment_parsed'].dt.to_period('M')
    monthly_analysis = df.groupby('month').agg({
        'amount_numeric': ['sum', 'count'],
        'buyer_company_name': lambda x: x.isnull().sum(),
        'product_code': lambda x: x.duplicated(keep=False).sum(),
        'date_of_payment_parsed': lambda x: x.isnull().sum()
    }).reset_index()
    
    monthly_analysis.columns = ['month', 'total_sales', 'transaction_count', 
                               'missing_customer', 'duplicate_products', 'invalid_dates']
    
    # Calculate monthly loss
    monthly_analysis['monthly_loss'] = (monthly_analysis['missing_customer'] * df['amount_numeric'].mean()) + \
                                      (monthly_analysis['duplicate_products'] * 650) + \
                                      (monthly_analysis['invalid_dates'] * 650)
    
    # Generate time trend chart
    fig, ax = plt.subplots(figsize=(18, 8))  # Increase chart width
    ax.plot(monthly_analysis['month'].astype(str), monthly_analysis['monthly_loss'], 
            marker='o', linewidth=2, markersize=8, color='#e17055')
    ax.set_title('Monthly Financial Loss Trend', fontsize=16, fontweight='bold')
    ax.set_xlabel('Month')
    ax.set_ylabel('Loss Amount ($)')
    
    # Optimize x-axis label display
    plt.xticks(rotation=60, fontsize=10, ha='right')  # Increase rotation angle, reduce font size, right align
    
    # Reduce number of displayed labels (show every 3 months)
    if len(monthly_analysis) > 12:
        for i, label in enumerate(ax.get_xticklabels()):
            if i % 3 != 0:
                label.set_visible(False)
    
    ax.grid(True, alpha=0.3)
    plt.tight_layout()
    trend_path = os.path.join(visualization_dir, 'monthly_loss_trend.png')
    plt.savefig(trend_path, dpi=300, bbox_inches='tight')
    plt.close()
    
    print(f"Monthly loss trend chart saved to {trend_path}")