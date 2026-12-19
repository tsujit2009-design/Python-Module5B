import numpy as np

rows = int(input("Enter number of rows: "))
cols = int(input("Enter number of columns: "))

print("Enter the elements row-wise (space-separated):")
data = []
for i in range(rows):
    row = list(map(int, input(f"Row {i + 1}: ").split()))
    data.append(row)

arr = np.array(data)
new_col = list(map(int, input(f"Enter {rows} elements for the new second column (space-separated): ").split()))

deleted = np.delete(arr, 1, axis=1)
updated = np.insert(deleted, 1, new_col, axis=1)

print("\nOriginal Array:")
print(arr)
print("\nUpdated Array (Second Column Replaced):")
print(updated)
