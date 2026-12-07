Python Program to swap two numbers without using third variable
Last Updated :
12 Jul, 2025
The task of swapping two numbers without using a third variable in Python involves taking two input values and exchanging their values using various techniques without the help of a temporary variable. For example, if x = 5 and y = 7 then after swapping, x = 7 and y = 5.

Using tuple unpacking
Tuple unpacking is the most preferred way to swap two variables in a single line. It uses Python’s built-in tuple feature, making the swap operation atomic and efficient. This method is widely used because it is both readable and fast.

Swapping two numbers in Python without using a third variable can be done using several methods. Here are the most common approaches:

1. Tuple Unpacking
Python allows swapping using tuple unpacking, which is both simple and elegant:

a, b = b, a

This line effectively swaps the values of a and b without needing a temporary variable.

2. Arithmetic Operations
Another method involves using arithmetic operations:

a = a + b
b = a - b
a = a - b

This method works by manipulating the values mathematically.

3. Bitwise XOR
Using the XOR operator is a more advanced technique:

a = a ^ b
b = a ^ b
a = a ^ b
x, y = 5, 7
​
print("Before swapping:", x, y)
​
# Swapping using tuple unpacking
x, y = y, x
​
print("After swapping:", x, y)

Output
Before swapping: 5 7
After swapping: 7 5
Explanation:

x, y = 5, 7 assigns the values 5 to x and 7 to y using tuple packing and unpacking in a single step.
x, y = y, x swaps the values of x and y by creating a temporary tuple (y, x) and unpacking it back into x and y.
Table of Content

Using airthmetic operations
Using xor bitwise operator
Using multiplcation and division method
Using airthmetic operations
This approach involves simple arithmetic operations to swap two numbers without using extra memory. It is based on adding and subtracting values but should be used carefully to avoid overflow issues in other languages.





x = 5
y = 7
​
print("Before swapping:", x, y)
​
# Swapping using arithmetic operations
x = x + y
y = x - y
x = x - y
​
print("After swapping:", x, y)

Output
Before swapping: 5 7
After swapping: 7 5
Explanation:

x = x + y → x = 5 + 7 = 12 : x holds the sum of both values (12) and y is still 7.
x: y = x - y → y = 12 - 7 = 5 : Now, y holds the original value of x (5).
y: x = x - y → x = 12 - 5 = 7 : Now, x holds the original value of y (7).
Using xor bitwise operator
XOR swapping technique operates at the bit level. It is a space-efficient method often used in low-level programming and system development. It avoids using extra space and works well when performance at the bit level is important.





x = 5
y = 7
​
print("Before swapping:", x, y)
​
# Swapping using XOR
x = x ^ y
y = x ^ y
x = x ^ y
​
print("After swapping:", x, y)

Output
Before swapping: 5 7
After swapping: 7 5
Explanation:

x = x ^ y → x = 5 ^ 7 = 2 : x holds the XOR result of 5 and 7 (2) and y is still 7.
y = x ^ y → y = 2 ^ 7 = 5 : Now, y holds the original value of x (5).
x = x ^ y → x = 2 ^ 5 = 7 : Now, x holds the original value of y (7).
Using multiplcation and division method
This method swaps values using multiplication and division. It is a mathematical approach but is less reliable due to division by zero and precision issues with floating-point numbers. It is not commonly recommended in modern programming practices.





x = 5
y = 7
​
print("Before swapping:", x, y)
​
# Swapping using multiplication and division
x = x * y
y = x // y
x = x // y
​
print("After swapping:", x, y)

Output
Before swapping: 5 7
After swapping: 7 5
Explanation:

x = x * y → x = 5 * 7 = 35 : x holds the product of both values (35) and y is still 7.
y = x // y → y = 35 // 7 = 5 : Now, y holds the original value of x (5).
x = x // y → x = 35 // 5 = 7 : Now, x holds the original value of y (7).