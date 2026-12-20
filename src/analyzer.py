import pandas as pd

# ==========================================
# CSV DATA QUALITY ANALYZER
# ==========================================

# Load the CSV dataset
df = pd.read_csv("data/employees.csv")

print("================================")
print("     CSV DATA QUALITY ANALYZER")
print("================================")

print("\nDataset loaded successfully!")


# ==========================================
# 1. DISPLAY FIRST 5 RECORDS
# ==========================================

print("\nFirst 5 Records:")
print(df.head())


# ==========================================
# 2. DATASET SIZE
# ==========================================

print("\n================================")
print("          DATASET SIZE")
print("================================")

print("Total Rows:", df.shape[0])
print("Total Columns:", df.shape[1])


# ==========================================
# 3. MISSING VALUE ANALYSIS
# ==========================================

print("\n================================")
print("       MISSING VALUE ANALYSIS")
print("================================")

# Count missing values in each column
missing_values = df.isnull().sum()

print("\nMissing Values Per Column:")
print(missing_values)


# ==========================================
# 4. MISSING VALUE PERCENTAGE
# ==========================================

# Calculate percentage of missing values
missing_percentage = (df.isnull().sum() / len(df)) * 100

print("\nMissing Value Percentage:")
print(missing_percentage.round(2))
# ==========================================
# 5. DUPLICATE ANALYSIS
# ==========================================

print("\n================================")
print("       DUPLICATE ANALYSIS")
print("================================")

# Check exact duplicate rows
duplicate_count = df.duplicated().sum()

print("\nExact Duplicate Rows:", duplicate_count)

if duplicate_count > 0:
    print("\nExact Duplicate Records:")
    print(df[df.duplicated(keep=False)])
else:
    print("\nNo exact duplicate rows found.")


# Check duplicate Employee IDs
duplicate_ids = df[df.duplicated(subset=["employee_id"], keep=False)]

print("\nDuplicate Employee IDs:", duplicate_ids["employee_id"].nunique())

if not duplicate_ids.empty:
    print("\nRecords with Duplicate Employee IDs:")
    print(duplicate_ids)
else:
    print("\nNo duplicate Employee IDs found.")
    # ==========================================
# 6. DATA TYPE ANALYSIS
# ==========================================

print("\n================================")
print("       DATA TYPE ANALYSIS")
print("================================")

print("\nColumn Data Types:")
print(df.dtypes)


# ==========================================
# 7. NUMERIC STATISTICAL SUMMARY
# ==========================================

print("\n================================")
print("       NUMERIC SUMMARY")
print("================================")

numeric_columns = df.select_dtypes(include="number")

print(numeric_columns.describe())

# ==========================================
# 8. DATA QUALITY SCORE
# ==========================================

print("\n================================")
print("       DATA QUALITY SCORE")
print("================================")

# Total number of cells in the dataset
total_cells = df.shape[0] * df.shape[1]

# Total missing values
total_missing = df.isnull().sum().sum()

# Completeness score
completeness_score = ((total_cells - total_missing) / total_cells) * 100

# Duplicate Employee ID count
duplicate_id_count = df.duplicated(
    subset=["employee_id"]
).sum()

# Uniqueness score
uniqueness_score = (
    (len(df) - duplicate_id_count) / len(df)
) * 100

# Overall quality score
overall_quality_score = (
    completeness_score + uniqueness_score
) / 2

print(f"\nCompleteness Score: {completeness_score:.2f}%")
print(f"Uniqueness Score: {uniqueness_score:.2f}%")
print(f"Overall Data Quality Score: {overall_quality_score:.2f}%")

# ==========================================
# 9. GENERATE DATA QUALITY REPORT
# ==========================================

print("\n================================")
print("       GENERATING REPORT")
print("================================")

report_path = "output/data_quality_report.txt"

with open(report_path, "w", encoding="utf-8") as report:

    report.write("========================================\n")
    report.write("         DATA QUALITY REPORT\n")
    report.write("========================================\n\n")

    report.write("DATASET INFORMATION\n")
    report.write("----------------------------------------\n")
    report.write(f"Total Rows: {df.shape[0]}\n")
    report.write(f"Total Columns: {df.shape[1]}\n\n")

    report.write("MISSING VALUES\n")
    report.write("----------------------------------------\n")
    report.write(missing_values.to_string())
    report.write("\n\n")

    report.write("MISSING VALUE PERCENTAGE\n")
    report.write("----------------------------------------\n")
    report.write(missing_percentage.round(2).to_string())
    report.write("\n\n")

    report.write("DUPLICATE ANALYSIS\n")
    report.write("----------------------------------------\n")
    report.write(f"Exact Duplicate Rows: {duplicate_count}\n")
    report.write(
        f"Duplicate Employee IDs: "
        f"{duplicate_ids['employee_id'].nunique()}\n\n"
    )

    report.write("DATA QUALITY SCORE\n")
    report.write("----------------------------------------\n")
    report.write(f"Completeness Score: {completeness_score:.2f}%\n")
    report.write(f"Uniqueness Score: {uniqueness_score:.2f}%\n")
    report.write(
        f"Overall Data Quality Score: {overall_quality_score:.2f}%\n"
    )

print("\nReport generated successfully!")
print("Report saved to:", report_path)