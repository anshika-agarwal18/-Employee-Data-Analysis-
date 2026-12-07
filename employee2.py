import pandas as pd

employees = pd.read_csv(r"C:\Users\HP\Downloads\archive\Employee.csv")

# Average payment tier (this is not the same as average salary)
average_tier = employees["PaymentTier"].mean()
print("Average payment tier:", average_tier)

# Count employees in each city
print("\nEmployees per city:")
print(employees["City"].value_counts())

# Keep employees with a payment tier above this value
threshold = 2
above_threshold = employees[employees["PaymentTier"] > threshold]

# Save filtered employees to a new CSV file
above_threshold.to_csv(
    r"C:\Users\HP\OneDrive\Documents\employees_above_threshold.csv",
    index=False
)

print("\nFiltered employees saved to employees_above_threshold.csv")
