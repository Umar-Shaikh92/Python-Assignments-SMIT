print("hello world")

# VARIABLES
print("VARIALES")

# Assignment 1: Simple Calculator
num1 = 10
num2 = 23
print(num1 + num2)
print(num1 - num2)
print(num1 * num2)
print(num1 / num2)

# Assignment 2: Personal Info Card
name = "Umar"
age = 20
hobby = "Exploring"
print(f"Hi I'm {name}👋🏼. I'm {age} years old, and my hobby is to {hobby}")

# Assignment 3: Temperature Converter
celsius = 25
fahrenheit = (celsius * 9/5) + 32
print("Celsius:", celsius, "°C")
print("Fahrenheit:", fahrenheit, "°F")

# Assignment 4: Area of Rectangle
Length = 5
Width = 10
Area = Length * Width
print(Area)

# Assignment 5: Salary Increment
salary = 50000
increment = (salary * 10) / 100
afterIncrement = (salary + increment)
print(salary)
print(afterIncrement)






# TUPLES
print("TUPLES")

# Assignment 1: Favorite Fruits
fruits = ("Apple", "Mango", "Banana", "Peach", "Orange")
print("The first fruit:", fruits[0])
print("The last fruit:", fruits[-1])
print("The total number of fruits:", len(fruits))

# Assignment 2: Tuple of Marks
marks = (78, 82, 90, 67, 100)
print(max(marks))
print(min(marks))

# Assignment 3: Tuple Slicing
numbers = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10)
print(numbers[:3])
print(numbers[-3:])
print(numbers[3:7])

# Assignment 4: Tuple Indexing
city = ('Karachi', 'Lahore', 'Islamabad', 'Multan')
print(city[1])
print(city[-1])

# Assignment 5: Count & Find in Tuple
colors = ('red', 'blue', 'red', 'green', 'red')
red_count = colors.count('red')
first_index = colors.index('red')
print(red_count)
print(first_index)






# LISTS
print("LIST") 

# Assignment 1: Student Names
studentList = ['Jhon', 'Doe', 'Sara', 'David', 'Stephen']
studentList.append('Imran')
studentList.remove('Doe')
print(studentList)

# Assignment 2: Shopping List
groceryList = ['milk', 'bread', 'eggs', 'rice', 'sugar']
groceryList[0] = 'butter'
print("Updated grocery list:", groceryList)
print("Total number of items:", len(groceryList))

# Assignment 3: Sorting Practice
randomNumber = [6, 4, 3, 2, 5, 1 ,7]
randomNumber.sort()
print(randomNumber)

# Assignment 4: Favorite Movies
movies = ['Titanic', 'Fast & Furious', 'Jumanji']
print(movies[ 0])
print(movies[-1])
print('Total Movies in List', len(movies))

# Assignment 5: Sum of Numbers
sumTheNumbers = [5, 10, 15, 20]
total = sum(sumTheNumbers)
average = total / len(sumTheNumbers)
print("Total sum of numbers:", total)
print("Average of numbers:", average)






# SETS
print("SETS")

# Assignment 1: Unique Numbers
setNumber = {1, 2, 2, 3, 4, 4, 5}
print(setNumber)

# Assignment 2: Set Operations
A = {1, 2, 3, 4}
B = {3, 4, 5, 6}
union_set = A.union(B)
intersection_set = A.intersection(B)
difference_set = A.difference(B)
print("Union:", union_set)
print("Intersection:", intersection_set)
print("Difference:", difference_set)






# DICTIONARIES
print("DICTIONARIES")

# Assignment 1: Student Info
student = {
  "name": "Ali",
  "age": 20,
  "grade": "A"
}
print(f"My name is {student['name']}, and I'm {student['age']} years old")