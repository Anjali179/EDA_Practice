import numpy as np 

marks = np.array([78, 65, 89, 45, 92, 56, 73, 88, 61, 95]) 
ages = np.array([20, 21, 19, 22, 20, 23, 21, 19, 22, 20]) 
sales = np.array([12000, 15000, 8000, 22000, 18000, 9500, 14000, 25000, 11000, 20000])

# Part A – Array Creation & Basics 

# 1. Create a NumPy array containing the numbers from 10 to 30.

arr = np.arange(10,31)

print(arr)

# 2. Create an array containing 10 zeros.

arr = np.zeros(10,dtype=int)

print(arr)

# 3. Create an array containing 8 ones.

arr = np.ones(8,dtype=int)

print(arr)

# 4. Create an array containing even numbers from 2 to 20 using NumPy.

arr = np.arange(2,21,2)

print(arr)

# 5. Display the following for the marks array: number of elements, dimensions, shape, and data type.

print("Number of elements:", marks.size)
print("Dimensions:", marks.ndim)
print("Shape:", marks.shape)
print("Data type:", marks.dtype)

# Part B – Indexing & Slicing

# 6. From the marks array, print the first element, last element, third element, and fifth element.

print("First element:", marks[0])
print("Last element:", marks[-1])
print("Third element:", marks[2])
print("Fifth element:", marks[4])

# 7. Print the first 5 elements of marks.

print(marks[0:5])

# 8. Print the last 4 elements of marks.

print(marks[-4:])

# 9. Print every alternate element from marks.

print(marks[::2])

# 10. Print the elements of marks in reverse order.

print(marks[::-1])

# Part C – NumPy Mathematical Operations

# 11. Add 5 marks to every student's marks. Do this using NumPy without using a loop.

new_marks = marks + 5
print(new_marks)

# 12. Increase every value in sales by 10%.

new_sales = sales * 1.10
print(new_sales)

# 13. Find the total sales.

print(np.sum(sales))

# 14. Find the average marks.

print(np.average(marks))

# 15. Find the maximum mark, minimum mark, and difference between maximum and minimum mark.

maximum = np.max(marks)
print("Maximum:", maximum)

minimum = np.min(marks)
print("Minimum:", minimum)

difference = maximum - minimum
print("Difference:", difference)

# Part D – Conditions & Boolean Indexing

# 16. Find all students who scored more than 75 marks.

result = marks[np.where(marks > 75)]
print(result)

# 17. Find all students who scored less than 60.

result = marks[np.where(marks < 60)]
print(result)

# 18. Find all marks between 60 and 90, including both 60 and 90.

result = marks[np.where((marks >= 60) & (marks <= 90))]
print(result)

# 19. Find the sales values that are greater than 15,000.

result = sales[np.where(sales > 15000)]
print(result)

# 20. Count how many students scored more than 80.

count = np.array(marks[np.where(marks > 80)])
print("students scored more than 80 =",np.size(count))

# 21. Replace all marks below 50 with 50.

new_marks = marks.copy()

new_marks[np.where(new_marks < 50)] = 50

print(new_marks)

# Part E – Reshape & 2D Arrays

# 22. Create numbers = np.arange(1, 13) and reshape the array into a 3 × 4 matrix.

numbers = np.arange(1, 13)
matrix = numbers.reshape(3, 4)

print(matrix)

# 23. From the 3 × 4 matrix, print the first row, last row, first column, and last column.

print("First row:", matrix[0])
print("Last row:", matrix[-1])
print("First column:", matrix[:, 0])
print("Last column:", matrix[:, -1])

# 24. From the matrix, extract [[2, 3], [6, 7]] using slicing.

print(matrix[0:2, 1:3])

# 25. Find the sum of each row and each column.

print("Row sums:", np.sum(matrix, axis=1))
print("Column sums:", np.sum(matrix, axis=0))


# Bonus Questions

# 26. Sort the marks array in ascending order.

print(np.sort(marks))

# 27. Sort the sales array in descending order. 

print(np.sort(sales)[::-1])

# 28. Find the index position of the student who scored the highest mark. 

print(np.argmax(marks))

# 29. Find the index position of the student who has the lowest mark. 

print(np.argmin(marks))

# 30. Calculate the difference between each student's mark and the average mark. 

average = np.average(marks)
difference = marks - average

print(difference)

# 31. Find the unique values from: arr = np.array([10, 20, 10, 30, 20, 40, 10, 50, 30]). 

arr = np.array([10, 20, 10, 30, 20, 40, 10, 50, 30])

print(np.unique(arr))

# 32. Create an array of numbers from 1 to 50 and find all even numbers, all odd numbers, and numbers divisible by 5.

arr = np.arange(1, 51)

even = arr[np.where(arr % 2 == 0)]
print("Even:", even)

odd = arr[np.where(arr % 2 != 0)]
print("Odd:", odd)

divisible_by_5 = arr[np.where(arr % 5 == 0)]
print("Divisible by 5:", divisible_by_5)

# 33. Create a 4 × 4 matrix containing numbers from 1 to 16 and find its maximum value, minimum value, row-wise sum, and column-wise sum.
 
matrix = np.arange(1, 17).reshape(4, 4)

print(matrix)

print("Maximum:", np.max(matrix))
print("Minimum:", np.min(matrix))
print("Row-wise sum:", np.sum(matrix, axis=1))
print("Column-wise sum:", np.sum(matrix, axis=0))
 
# 34. Create a = np.array([10,20,30,40,50]) and b = np.array([5,15,25,35,45]). Find addition, subtraction, multiplication, and division. 

a = np.array([10, 20, 30, 40, 50])
b = np.array([5, 15, 25, 35, 45])

print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)

# 35. Using marks, create a new array where marks ≥ 90 → Excellent, ≥ 75 → Good, ≥ 50 → Average, and < 50 → Needs Improvement.

result = np.where(marks >= 90, "Excellent",
         np.where(marks >= 75, "Good",
         np.where(marks >= 50, "Average","Needs Improvement")))

print(result)

