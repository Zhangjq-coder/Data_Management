# TechWings Corp Data Quality Project

## Project Overview

This project aims to evaluate the impact of data quality issues on TechWings Corp's financial performance by analyzing the provided dataset to identify data defects and calculate the potential financial losses associated with these issues.

### Project Structure

```
TechWings_Data_Quality_Project/
├── analysis_scripts/      # Python analysis scripts
├── reports/               # analysis reports
├── visualizations/        # visualizations
├── data/                  # original data and data summary
└── governance_docs/       # data governance docs
```


## Project Content

### Major Discovery
- **Total Financial Impact**: $2,282,131.65
- **Data Integrity**: 74.4%
- **Main Problem**: Product Code Repeats, Customer Data Missing

### Directory Explanation

#### analysis_scripts/
- `part1_analysis.py`: Part I analysis script (data quality problems and financial losses associated)
- `part2_analysis.py`: Part II analysis script (financial KPI and dashboard)
- `part3_analysis.py`: Part III analysis script (data governance and data directory)
- `read_data.py`: data reading and exploration script
- `check_columns.py`: column name checking script
- `check_column_details.py`: column name detailed checking script

#### reports/
- `part1_analysis_report.txt`: Part I analysis report
- `part2_analysis_report.txt`: Part II analysis report
- `part3_analysis_report.txt`: Part III analysis report
- `project_summary.md`: project summary report

#### visualizations/
- `part1_visualization.png`: Part I analysis chart
- `part2_dashboard.png`: Part II dashboard
- `monthly_loss_trend.png`: Monthly loss trend chart

#### data/
- `TechWings_Corp_Enriched_WithErrors.xlsx`: original data set
- `data_summary.txt`: data summary information

#### governance_docs/
- `data_catalog.xlsx`: data catalog Excel file
- `data_governance_plan.md`: data governance plan

## Execution Explanation

### Environment Requirements
- Python 3.8+
- pandas, numpy, matplotlib, openpyxl

### Install Dependencies
```bash
pip install pandas numpy matplotlib openpyxl
```

### Execution Steps
1. First run the data exploration script: `python read_data.py`
2. Run Part I, II, III analysis scripts in order
3. View the generated reports and visualizations

## Key Results

### Financial Impact Analysis
- **Sales Department**: $864,481.65 (37.9%)
- **Manufacturing Department**: $742,300.00 (32.5%)
- **Logistics Department**: $375,050.00 (16.4%)
- **Customer Support Department**: $300,300.00 (13.2%)

### Data Quality Metrics
- **Data Completeness**: 74.4%
- **Duplicate Record Rate**: 0.1%
- **Date Field Consistency**: 85.9%

## Recommended Actions

1. **Prioritize resolving duplicate product code issues**
2. **Implement data validation rules**
3. **Establish monitoring systems**
4. **Initiate data governance plan**

## Return on Investment Analysis
- **Total Investment**: $100,000
- **Expected Annual Return**: $2,482,131
- **Payback Period**: 0.5 months
- **Annual Return Rate**: 2,482%

---

**Project Completion Date**: December 10, 2025  
**Analysis Tools**: Python 3.12, pandas, matplotlib