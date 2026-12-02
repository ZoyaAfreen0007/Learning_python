'''Nested Tuple Calculation

Given:

students = (
    ("Ali", 80, 75, 90),
    ("Sara", 85, 90, 88),
    ("John", 70, 65, 78)
)

Find:

Each student's total marks
Each student's average
The student with the highest average
'''


students = (
    ("Ali", 80, 75, 90),
    ("Sara", 85, 90, 88),
    ("John", 70, 65, 78)
)

highest_avg = 0
top_student = ""

for student in students:
    name = student[0]
    marks = student[1:]

    total = sum(marks)
    average = total / len(marks)

    print(name)
    print("Total:", total)
    print("Average:", average)

    if average > highest_avg:
        highest_avg = average
        top_student = name

print("\nStudent with highest average:", top_student)
print("Highest average:", highest_avg)




'''Find Second Largest

Find the second-largest element in a tuple without using sort() or sorted().

Example:

numbers = (10, 45, 23, 89, 67, 89)'''




numbers = (10, 45, 23, 89, 67, 89)

largest = float('-inf')
second_largest = float('-inf')

for num in numbers:
    if num > largest:
        second_largest = largest
        largest = num
    elif num > second_largest and num != largest:
        second_largest = num

print("Second largest:", second_largest)



'''Function to Find Maximum and Minimum
Write a function:

find_min_max(numbers)

that accepts a tuple and returns both the minimum and maximum without using min() or max().'''



def find_min_max(numbers):
    minimum = numbers[0]
    maximum = numbers[0]

    for num in numbers:
        if num < minimum:
            minimum = num

        if num > maximum:
            maximum = num

    return minimum, maximum


numbers = (10, 45, 23, 89, 67, 12)

result = find_min_max(numbers)

print("Minimum:", result[0])
print("Maximum:", result[1])


'''Tuple Analysis Function

Write a function:

analyze(numbers)

For:

numbers = (10, 20, 15, 20, 30, 10, 40, 15, 50)

The function should return:

Total elements
Sum
Average
Maximum
Minimum
Number of even elements
Number of odd elements
Number of duplicate values

Restrictions: Don't use sort(), sorted(), Counter, min(), or max().'''


def analyze(numbers):
    total_elements = 0
    total_sum = 0
    even_count = 0
    odd_count = 0

    # Find total, sum, even and odd
    for num in numbers:
        total_elements += 1
        total_sum += num

        if num % 2 == 0:
            even_count += 1
        else:
            odd_count += 1

    average = total_sum / total_elements

    # Find maximum and minimum
    maximum = numbers[0]
    minimum = numbers[0]

    for num in numbers:
        if num > maximum:
            maximum = num

        if num < minimum:
            minimum = num

    # Count duplicate values
    duplicate_count = 0

    for i in range(total_elements):
        count = 0

        for j in range(total_elements):
            if numbers[i] == numbers[j]:
                count += 1

        if count > 1:
            # Count each duplicated value only once
            already_counted = False

            for k in range(i):
                if numbers[k] == numbers[i]:
                    already_counted = True
                    break

            if not already_counted:
                duplicate_count += 1

    return (
        total_elements,
        total_sum,
        average,
        maximum,
        minimum,
        even_count,
        odd_count,
        duplicate_count
    )


numbers = (10, 20, 15, 20, 30, 10, 40, 15, 50)

result = analyze(numbers)

print("Total elements:", result[0])
print("Sum:", result[1])
print("Average:", result[2])
print("Maximum:", result[3])
print("Minimum:", result[4])
print("Number of even elements:", result[5])
print("Number of odd elements:", result[6])
print("Number of duplicate values:", result[7])




'''
Write a function named multiply_all that accepts any number of numerical arguments and returns their product. If no arguments are passed, it should return 1. '''
def multiply_all(*args):
    # args is treated as a tuple internally
    product = 1
    for num in args:
        product *= num
    return product

print(multiply_all(2, 3, 4))  # Output: 24
print(multiply_all())         # Output: 1


'''
Frequency of an Element
Write a function that accepts a tuple and an element, then returns how many times that element occurs without using count().
'''
def frequency(t, element):
    count = 0

    for item in t:
        if item == element:
            count += 1

    return count


t = (1, 2, 3, 2, 4, 2, 5)
print(frequency(t, 2))


'''
Tuple Compression
Write a function that converts:

(1, 1, 1, 2, 2, 3, 3, 3)

into:

((1, 3), (2, 2), (3, 3))
'''
def compress_tuple(t):
    result = []
    i = 0

    while i < len(t):
        value = t[i]
        count = 0

        while i < len(t) and t[i] == value:
            count += 1
            i += 1

        result.append((value, count))

    return tuple(result)


t = (1, 1, 1, 2, 2, 3, 3, 3)

print(compress_tuple(t))


'''
Return Top 3 Values
Write a function that returns the three largest elements of a tuple without using sort() or sorted().
'''

def top_three(t):
    first = second = third = float('-inf')

    for num in t:
        if num > first:
            third = second
            second = first
            first = num
        elif num > second:
            third = second
            second = num
        elif num > third:
            third = num

    return (first, second, third)


t = (10, 5, 25, 8, 30, 15, 20)
print(top_three(t))


'''
Nested Tuple Sum
Write a function that accepts a nested tuple:

t = ((1, 2), (3, 4), (5, 6))

and returns the total sum of all elements.
'''

def nested_sum(t):
    total = 0

    for sub_tuple in t:
        for num in sub_tuple:
            total += num

    return total


t = ((1, 2), (3, 4), (5, 6))
print(nested_sum(t))


'''
Palindrome Tuple
Write a function that checks whether a tuple is a palindrome without converting it into a string.

(1, 2, 3, 2, 1) → True
(1, 2, 3, 4) → False
'''
def is_palindrome(t):
    for i in range(len(t) // 2):
        if t[i] != t[len(t) - 1 - i]:
            return False
    return True


print(is_palindrome((1, 2, 3, 2, 1)))  
print(is_palindrome((1, 2, 3, 4)))      


'''
Sum of Tuple Elements
Write a function to calculate the sum of all elements in a tuple without using sum().
'''

def tuple_sum(t):
    total = 0

    for i in t:
        total += i

    return total


t = (10, 20, 30, 40, 50)

print(tuple_sum(t))



#Given t = (10, 20, 30, 40, 50), find the second-largest element without using max() or sorting.


t = (10, 20, 30, 40, 50)

largest = t[0]
second_largest = t[0]

for i in t:
    if i > largest:
        second_largest = largest
        largest = i
    elif i > second_largest and i != largest:
        second_largest = i

print("Second largest element:", second_largest)


#. Given t = (1, 2, 2, 3, 3, 3, 4), create a tuple containing each distinct element only once, preserving the original order.

t = (1, 2, 2, 3, 3, 3, 4)

result = ()

for i in t:
    if i not in result:
        result = result + (i,)

print(result)

'''Given t = ((1, 2), (3, 4), (5, 6)), calculate the sum of all the numbers in the nested tuple.'''

t = ((1, 2), (3, 4), (5, 6))

total = 0

for i in t:
    for j in i:
        total = total + j

print("Sum:", total)


'''Given t = (10, 20, 30, 40, 50), find the pair of elements whose sum equals 60.
'''


t = (10, 20, 30, 40, 50)

for i in range(len(t)):
    for j in range(i + 1, len(t)):
        if t[i] + t[j] == 60:
            print(t[i], t[j])


#. Given t = (4, 7, 2, 9, 5, 8), find the longest continuous sequence of increasing numbers.
t = (4, 7, 2, 9, 5, 8)

longest = (t[0],)
current = (t[0],)

for i in range(1, len(t)):
    if t[i] > t[i - 1]:
        current = current + (t[i],)
    else:
        current = (t[i],)

    if len(current) > len(longest):
        longest = current

print("Longest increasing sequence:", longest)
print("Length:", len(longest))


'''Convert the list [10, 20, 30, 40] into a tuple, then calculate its sum without using sum().'''

numbers = [10, 20, 30, 40]

t = tuple(numbers)

total = 0

for i in t:
    total = total + i

print("Tuple:", t)
print("Sum:", total)


'''Given t = (2, 4, 6, 8, 10), check whether every element is even.'''

t = (2, 4, 6, 8, 10)

for i in t:
    if i % 2 != 0:
        print("Not all elements are even")
        break
else:
    print("All elements are even")


'''Given t = (10, 20, 30) and u = (40, 50, 60), combine them into one tuple.'''

t = (10, 20, 30)
u = (40, 50, 60)

result = t + u

print(result)

'''Find the third-largest distinct element

Given t = (12, 45, 23, 45, 67, 34, 67, 56), find the third-largest distinct element without using max(), sorted(), or sort().'''


largest = float('-inf')
second_largest = float('-inf')
third_largest = float('-inf')

for i in t:
    if i > largest:
        third_largest = second_largest
        second_largest = largest
        largest = i
    elif i > second_largest and i != largest:
        third_largest = second_largest
        second_largest = i
    elif i > third_largest and i != second_largest and i != largest:
        third_largest = i

print("Third-largest distinct element:", third_largest)


'''Find all pairs with a target sum

Given t = (2, 7, 11, 15, 3, 6, 9) and target = 18, print every unique pair whose sum equals the target.'''

t = (2, 7, 11, 15, 3, 6, 9)
target = 18

for i in range(len(t)):
    for j in range(i + 1, len(t)):
        if t[i] + t[j] == target:
            print(t[i], t[j])

'''Flatten a nested tuple

Given t = ((1, 2), (3, 4, 5), (6,), (7, 8, 9)), convert it into a single tuple: (1, 2, 3, 4, 5, 6, 7, 8, 9). Do not use list comprehensions.'''

t = ((1, 2), (3, 4, 5), (6,), (7, 8, 9))

result = ()

for i in t:
    for j in i:
        result = result + (j,)

print(result)


'''Find the longest increasing continuous sequence

Given t = (3, 5, 7, 2, 4, 6, 8, 1, 9, 10, 11), find the longest continuous strictly increasing sequence and its length.'''


t = (3, 5, 7, 2, 4, 6, 8, 1, 9, 10, 11)

longest = (t[0],)
current = (t[0],)

for i in range(1, len(t)):
    if t[i] > t[i - 1]:
        current = current + (t[i],)
    else:
        current = (t[i],)

    if len(current) > len(longest):
        longest = current

print("Longest increasing sequence:", longest)
print("Length:", len(longest))


'''Flatten a nested tuple

Given t = ((1, 2), (3, 4, 5), (6,), (7, 8, 9)), convert it into a single tuple: (1, 2, 3, 4, 5, 6, 7, 8, 9). Do not use list comprehensions.
Python Program'''



t = ((1, 2), (3, 4, 5), (6,), (7, 8, 9))

result = ()

for i in t:
    for j in i:
        result = result + (j,)

print("Flattened tuple:", result)


'''Given t = (3, 5, 3, 7, 5, 3, 9, 5, 5, 2), find the element that occurs most frequently and its frequency. If tied, report all tied elements.'''



t = (3, 5, 3, 7, 5, 3, 9, 5, 5, 2)

max_frequency = 0
result = ()

for i in t:
    frequency = t.count(i)

    if frequency > max_frequency:
        max_frequency = frequency
        result = (i,)
    elif frequency == max_frequency and i not in result:
        result = result + (i,)

print("Most frequent elements:", result)
print("Frequency:", max_frequency)



'''Check whether two tuples are rotations

Given a = (1, 2, 3, 4, 5) and b = (3, 4, 5, 1, 2), determine whether b is a circular rotation of a without converting either tuple to a list.'''


a = (1, 2, 3, 4, 5)
b = (3, 4, 5, 1, 2)

if len(a) == len(b) and b in (a + a):
    print("Both tuples are circular rotations")
else:
    print("Both tuples are not circular rotations")






'''Find the second-largest unique element
Given a tuple, find the second-largest unique number without converting it into a list or set.'''


numbers = (10, 20, 30, 20, 40, 50, 40)
numbers = (10, 20, 30, 20, 40, 50, 40)
unique_numbers = tuple(dict.fromkeys(numbers))
sorted_numbers = tuple(sorted(unique_numbers))
print(sorted_numbers[-2])


'''Count the frequency of every element
Find how many times each element occurs in a tuple.'''



data = (1, 2, 3, 2, 4, 1, 2, 5, 3, 2)
data = (1, 2, 3, 2, 4, 1, 2, 5, 3, 2)
    for item in dict.fromkeys(data):
        print(item, "occurs", data.count(item), "times")



'''Find common elements between two tuples
Find the common elements without repeating them.
a = (10, 20, 30, 40, 50)b = (30, 40, 50, 60, 70)'''

a = (10, 20, 30, 40, 50)
b = (30, 40, 50, 60, 70)
result = tuple(x for x in dict.fromkeys(a) if x in b)
print(result)



'''Reverse a tuple without using reverse()
numbers = (10, 20, 30, 40, 50, 60)'''

numbers = (10, 20, 30, 40, 50, 60)
result = numbers[::-1]
print(result)


'''Find the index of the last occurrence
Find the last occurrence of 20 in the tuple.
numbers = (10, 20, 30, 20, 40, 20, 50)'''

numbers = (10, 20, 30, 20, 40, 20, 50)
result = len(numbers) - 1 - numbers[::-1].index(20)
print(result)



'''Remove all occurrences of a given element
Remove every occurrence of 30 without converting the tuple into a list.
numbers = (10, 30, 20, 30, 40, 30, 50)'''


numbers = (10, 30, 20, 30, 40, 30, 50)
result = tuple(x for x in numbers if x != 30)
print(result)


'''Swap the first and last elements
Swap the first and last elements of the tuple.
numbers = (5, 10, 15, 20, 25)'''

numbers = (5, 10, 15, 20, 25)
result = (numbers[-1],) + numbers[1:-1] + (numbers[0],)
print(result)


'''Flatten a nested tuple
Convert a two-level nested tuple into a single tuple.
data = ((1, 2), (3, 4), (5, 6))'''

data = ((1, 2), (3, 4), (5, 6))
result = tuple(item for group in data for item in group)
print(result)


'''Find elements that appear exactly twice
numbers = (1, 2, 3, 2, 4, 3, 5, 6, 3, 1)'''

numbers = (1, 2, 3, 2, 4, 3, 5, 6, 3, 1)
result = tuple(   
    x for x in dict.fromkeys(numbers)    
    if numbers.count(x) == 2)
print(result)

'''Rotate a tuple to the right by two positions
numbers = (10, 20, 30, 40, 50, 60)'''

numbers = (10, 20, 30, 40, 50, 60)
k = 2
k = k % len(numbers)
result = numbers[-k:] + numbers[:-k]
print(result)


'''Find pairs whose sum equals a target
Find all pairs of elements whose sum equals 10.'''


numbers = (2, 3, 4, 5, 6, 7, 8)
target = 10
result = tuple(   
    (numbers[i], numbers[j])   
    for i in range(len(numbers)) 
    for j in range(i + 1, len(numbers)) 
    if numbers[i] + numbers[j] == target)
print(result)

'''Sort a tuple of tuples by the second element
data = (    ("A", 500),    ("B", 200),    ("C", 800),    ("D", 300))'''

data = (    ("A", 500),    ("B", 200),    ("C", 800),    ("D", 300))
result = tuple(sorted(data, key=lambda x: x[1]))
print(result)

'''Find the maximum and minimum values in a nested tuple
data = ((10, 20), (5, 40), (15, 2), (50, 30))'''


data = ((10, 20), (5, 40), (15, 2), (50, 30))
flattened = tuple(x for group in data for x in group)
print("Maximum:", max(flattened))
print("Minimum:", min(flattened))


'''Unpack a tuple with starred expressions
Extract the first element, last element, and all middle elements separately.
data = (10, 20, 30, 40, 50, 60)'''

data = (10, 20, 30, 40, 50, 60)
first, *middle, last = data
print("First:", first)
print("Middle:", tuple(middle))
print("Last:", last)


'''Find the cumulative sum as a tuple
numbers = (10, 20, 30, 40, 50)'''


numbers = (10, 20, 30, 40, 50)
total = 0
result = ()
for num in numbers: 
    total += num    
    result += (total,)
print(result)


'''Identify the highest-performing product category
You have sales data stored in a tuple.
sales = (    ("Electronics", 50000),    ("Furniture", 35000),    ("Clothing", 60000),    ("Food", 25000))
Find the category with the highest sales.'''


sales = (("Electronics", 50000),    ("Furniture", 35000),    ("Clothing", 60000),    ("Food", 25000))
highest = max(sales, key=lambda x: x[1])
print("Highest category:", highest[0])
print("Sales:", highest[1])




'''Identify loss-making products
Given product sales and expenses, identify products making a loss.
data = (    ("Laptop", 50000, 30000),    ("Mobile", 40000, 45000),    ("Tablet", 30000, 20000),    ("Printer", 15000, 18000))'''


data = (    ("Laptop", 50000, 30000), 
            ("Mobile", 40000, 45000),
            ("Tablet", 30000, 20000),  
            ("Printer", 15000, 18000)   )

result = tuple(    (product, sales - expenses)   
               for product, sales, expenses in data   
               if sales < expenses)

print(result)


'''Calculate the profit margin for each product
data = (    ("Laptop", 50000, 10000),  
            ("Mobile", 40000, 8000),  
            ("Tablet", 30000, 9000)   )'''


data = (    ("Laptop", 50000, 10000),    ("Mobile", 40000, 8000),    ("Tablet", 30000, 9000))
for product, sales, profit in data: 
    margin = (profit / sales) * 100 
    print(f"{product}: {margin:.1f}%")

'''Identify months where sales declined
Given monthly sales, identify months in which sales decreased compared with the previous month.
sales = (    ("January", 50000),    ("February", 60000),    ("March", 45000),    ("April", 70000),    ("May", 55000),    ("June", 40000))'''


sales = (    ("January", 50000),    ("February", 60000),    ("March", 45000),    ("April", 70000),    ("May", 55000),    ("June", 40000))
for i in range(1, len(sales)): 
    previous_month = sales[i - 1]  
    current_month = sales[i]    
    if current_month[1] < previous_month[1]:  
        decline = previous_month[1] - current_month[1]   
        print(current_month[0],"Sales declined by", decline )


'''Create a complete sales performance summary
This is the most challenging question.

Given the following data:
sales = (    ("Laptop", 50000, 10000),    ("Mobile", 40000, 5000),    ("Tablet", 30000, 9000),    ("Printer", 20000, 2000),    ("Monitor", 25000, 3000))

'''

sales = (("Laptop", 50000, 10000),("Mobile", 40000, 5000), ("Tablet", 30000, 9000), ("Printer", 20000, 2000),("Monitor", 25000, 3000))
total_sales = sum(item[1] for item in sales)
total_profit = sum(item[2] for item in sales)
average_sales = total_sales / len(sales)
most_profitable = max(sales, key=lambda x: x[2])
least_profitable = min(sales, key=lambda x: x[2])
profit_margin = (total_profit / total_sales) * 100
print("Total Sales:", total_sales)
print("Total Profit:", total_profit)
print("Average Sales:", average_sales)
print("Most Profitable Product:", most_profitable[0])
print("Lowest Profitable Product:", least_profitable[0])
print("Overall Profit Margin:", round(profit_margin, 2), "%")



'''Identify months where sales declined
Given monthly sales, identify months in which sales decreased compared with the previous month.
sales = (    ("January", 50000),    ("February", 60000),    ("March", 45000),    ("April", 70000),    ("May", 55000),    ("June", 40000))'''

sales = (    ("January", 50000),    ("February", 60000),    ("March", 45000),    ("April", 70000),    ("May", 55000),    ("June", 40000))
for i in range(1, len(sales)):   
    previous_month = sales[i - 1] 
    current_month = sales[i]   
if current_month[1] < previous_month[1]:    
    decline = previous_month[1] - current_month[1]        
print( current_month[0], "Sales declined by", decline )



















