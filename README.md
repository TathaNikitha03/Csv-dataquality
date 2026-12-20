# CSV Data Quality Analyzer

A lightweight Python-based data profiling tool that analyzes CSV datasets and identifies common data quality issues such as missing values, duplicate records, and duplicate business keys.

The tool also calculates data quality metrics and automatically generates a text-based data quality report.

## Features

- Load and analyze CSV datasets
- Display dataset dimensions
- Detect missing values
- Calculate missing value percentages
- Detect exact duplicate records
- Detect duplicate employee IDs
- Analyze column data types
- Generate descriptive statistics for numeric columns
- Calculate completeness score
- Calculate uniqueness score
- Generate an overall data quality score
- Automatically generate a data quality report

## Technologies Used

- Python
- Pandas

## Project Structure

```text
csv-dataquality-analyzer/
│
├── data/
│   └── employees.csv
│
├── output/
│   └── data_quality_report.txt
│
├── src/
│   └── analyzer.py
│
├── .gitignore
├── README.md
└── requirements.txt