# NumPy Program: Column-wise Sorting of a 2D Array

## 🎯 Aim
To write a **NumPy** program that sorts the elements in each column of a given 2D array in ascending order.

## 🧠 Algorithm

1. **Import NumPy**: Start by importing the NumPy library.
2. **Get Input**: Accept a 2D NumPy array from the user.
3. **Sort Column-wise**: Use the `np.sort()` function with `axis=0` to sort each column in ascending order.
4. **Store Result**: Store the sorted result in a new array.
5. **Display Output**: Print the original array and the column-wise sorted array.

## 🧾 Program

Source file: [Question-1.py](Question-1.py)

```python
import numpy as np

rows = int(input("Enter number of rows: "))
cols = int(input("Enter number of columns: "))

print("Enter the elements row-wise (space-separated):")
data = []
for i in range(rows):
    row = list(map(int, input(f"Row {i + 1}: ").split()))
    data.append(row)

arr = np.array(data)
sorted_arr = np.sort(arr, axis=0)

print("\nOriginal 2D Array:")
print(arr)
print("\nColumn-wise Sorted Array:")
print(sorted_arr)
```

## Output

![Question-1 Output](screenshots/Question-1.png)

## Result

Thus, the NumPy program to sort a 2D array column-wise in ascending order was executed and verified successfully.
