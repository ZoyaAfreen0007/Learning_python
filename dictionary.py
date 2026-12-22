'''Given:

employees = {
    "E01": {"name": "Ali", "salary": 45000},
    "E02": {"name": "Sara", "salary": 55000},
    "E03": {"name": "John", "salary": 40000},
    "E04": {"name": "Zoya", "salary": 65000}
}

Write a program to:

Find the employee with the highest salary.
Find the average salary.
Display employees earning more than the average salary.
Increase everyone's salary by 10%.
Store the updated salaries in the dictionary.'''

employees = {
    "E01": {"name": "Ali", "salary": 45000},
    "E02": {"name": "Sara", "salary": 55000},
    "E03": {"name": "John", "salary": 40000},
    "E04": {"name": "Zoya", "salary": 65000}
}

# 1. Find employee with highest salary
highest_employee = max(employees, key=lambda emp: employees[emp]["salary"])

print("Highest Salary Employee:")
print(employees[highest_employee]["name"], employees[highest_employee]["salary"])


# 2. Find average salary
total_salary = sum(emp["salary"] for emp in employees.values())
average_salary = total_salary / len(employees)

print("\nAverage Salary:", average_salary)


# 3. Display employees earning more than average salary
print("\nEmployees earning more than average:")

for emp_id, emp in employees.items():
    if emp["salary"] > average_salary:
        print(emp_id, emp["name"], emp["salary"])


# 4. Increase everyone's salary by 10%
# 5. Store updated salaries in dictionary

for emp in employees.values():
    emp["salary"] = emp["salary"] * 1.10


print("\nUpdated Employee Salaries:")

for emp_id, emp in employees.items():
    print(emp_id, emp["name"], emp["salary"])



'''Write a function that accepts a dictionary containing integer values and returns the number of even and odd values.'''

def count_even_odd(d):
    even = 0
    odd = 0

    for value in d.values():
        if value % 2 == 0:
            even += 1
        else:
            odd += 1

    return even, odd


d = {"a": 10, "b": 15, "c": 22, "d": 31, "e": 40}

print(count_even_odd(d))


'''
Write a function that combines two dictionaries. If a key exists in both dictionaries, add their values.
'''

def add_common_values(d1, d2):
    result = {}

    for key in d1:
        result[key] = d1[key]

    for key in d2:
        if key in result:
            result[key] += d2[key]
        else:
            result[key] = d2[key]

    return result


d1 = {"a": 10, "b": 20, "c": 30}
d2 = {"b": 5, "c": 10, "d": 15}

print(add_common_values(d1, d2))

'''Write a function to calculate the sum of all values without using sum().'''

def dictionary_sum(d):
    total = 0

    for value in d.values():
        total += value

    return total


d = {"a": 10, "b": 20, "c": 30}

print(dictionary_sum(d))


'''Write a function that accepts a dictionary and returns the key having the maximum value.'''

def max_value_key(d):
    max_key = None
    max_value = float('-inf')

    for key in d:
        if d[key] > max_value:
            max_value = d[key]
            max_key = key

    return max_key


d = {"A": 45, "B": 78, "C": 32, "D": 90}

print(max_value_key(d))


'''Write a function that returns the character occurring most frequently in a string.'''

def most_frequent(s):
    freq = {}

    for char in s:
        if char in freq:
            freq[char] += 1
        else:
            freq[char] = 1

    max_char = None
    max_count = 0

    for char in freq:
        if freq[char] > max_count:
            max_count = freq[char]
            max_char = char

    return max_char


print(most_frequent("programming"))


'''Write a function that merges two dictionaries into one dictionary.'''

def merge_dicts(d1, d2):
    result = {}

    for key, value in d1.items():
        result[key] = value

    for key, value in d2.items():
        result[key] = value

    return result


d1 = {"a": 10, "b": 20}
d2 = {"c": 30, "d": 40}

print(merge_dicts(d1, d2))


'''Write a function that returns the key whose value is the longest string.'''

def longest_value_key(d):
    longest_key = None
    longest_length = 0

    for key, value in d.items():
        if len(value) > longest_length:
            longest_length = len(value)
            longest_key = key

    return longest_key


d = {
    "a": "Python",
    "b": "Data Science",
    "c": "SQL",
    "d": "Machine Learning"
}

print(longest_value_key(d))


'''Given a nested dictionary of employees, find the employee with the highest salary in each department.'''

def highest_salary_by_department(company):
    result = {}

    for department, employees in company.items():

        highest_employee = None
        highest_salary = -1

        for employee, salary in employees.items():
            if salary > highest_salary:
                highest_salary = salary
                highest_employee = employee

        result[department] = highest_employee

    return result


company = {
    "IT": {
        "Rahul": 50000,
        "Aman": 70000,
        "Priya": 60000
    },

    "HR": {
        "Neha": 45000,
        "Riya": 55000
    },

    "Sales": {
        "Arjun": 40000,
        "Karan": 65000
    }
}

print(highest_salary_by_department(company))


'''Write a function that accepts a sentence and returns a dictionary containing the frequency of every word.'''

def word_frequency(sentence):
    result = {}

    words = sentence.lower().split()

    for word in words:
        if word in result:
            result[word] += 1
        else:
            result[word] = 1

    return result


sentence = "python is easy and python is powerful"

print(word_frequency(sentence))


'''Using the same nested dictionary structure, return the student having the highest average marks.'''

def best_student(students):
    best = None
    highest_average = -1

    for student, subjects in students.items():
        total = 0
        count = 0

        for marks in subjects.values():
            total += marks
            count += 1

        average = total / count

        if average > highest_average:
            highest_average = average
            best = student

    return best


students = {
    "A": {"Math": 80, "Python": 90, "SQL": 70},
    "B": {"Math": 60, "Python": 75, "SQL": 85},
    "C": {"Math": 90, "Python": 95, "SQL": 88}
}

print(best_student(students))


'''students = {
    "A": {"Math": 70, "Python": 80, "SQL": 65},
    "B": {"Math": 30, "Python": 75, "SQL": 80},
    "C": {"Math": 60, "Python": 55, "SQL": 70}
}

Write a function that returns students who scored at least 40 in every subject.'''

def passed_students(students):
    result = []

    for student in students:
        passed = True

        for marks in students[student].values():
            if marks < 40:
                passed = False
                break

        if passed:
            result.append(student)

    return result


students = {
    "A": {"Math": 70, "Python": 80, "SQL": 65},
    "B": {"Math": 30, "Python": 75, "SQL": 80},
    "C": {"Math": 60, "Python": 55, "SQL": 70}
}

print(passed_students(students))



'''Given a nested dictionary of employees, find the employee with the highest salary in each department.'''

def highest_salary_by_department(company):
    result = {}

    for department, employees in company.items():

        highest_employee = None
        highest_salary = -1

        for employee, salary in employees.items():
            if salary > highest_salary:
                highest_salary = salary
                highest_employee = employee

        result[department] = highest_employee

    return result


company = {
    "IT": {
        "Rahul": 50000,
        "Aman": 70000,
        "Priya": 60000
    },

    "HR": {
        "Neha": 45000,
        "Riya": 55000
    },

    "Sales": {
        "Arjun": 40000,
        "Karan": 65000
    }
}

print(highest_salary_by_department(company))


'''If a key exists in both dictionaries, multiply their values. Otherwise, keep the existing value.'''

def multiply_common(d1, d2):
    result = {}

    for key, value in d1.items():
        result[key] = value

    for key, value in d2.items():
        if key in result:
            result[key] *= value
        else:
            result[key] = value

    return result


d1 = {"a": 2, "b": 3, "c": 4}
d2 = {"b": 5, "c": 2, "d": 10}

print(multiply_common(d1, d2))


'''Write a function that removes duplicate values from a dictionary. Keep the first occurrence of each value.'''

def remove_duplicate_values(d):
    result = {}
    seen = []

    for key, value in d.items():
        if value not in seen:
            result[key] = value
            seen.append(value)

    return result


d = {"a": 10, "b": 20, "c": 10, "d": 30, "e": 20}

print(remove_duplicate_values(d))


users = "{[()]}"

opening_stack = []
closing_stack = []

pairs = {
    '(': ')',
    '[': ']',
    '{': '}'
}

for char in users:

    if char in '([{':
        opening_stack.append(char)

    elif char in ')]}':
        if opening_stack and pairs[opening_stack[-1]] == char:
            opening_stack.pop()
            closing_stack.append(char)
        else:
            print("Wrong bracket sequence")
print (opening_stack)
print (closing_stack)

else:
    if not opening_stack:
        print("Correct bracket sequence")
        print("Opening stack:", opening_stack)
        print("Closing stack:", closing_stack)
    else:
        print("Wrong bracket sequence")



'''Find the student with the highest marks.
Given the following dictionary, find the student who scored the highest marks without using the max() function.
students = {    "Aman": 78,    "Riya": 92,    "Karan": 85,    "Zoya": 96,    "Rahul": 88}'''



Solution:
highest = 0
topper = ""
for name, marks in students.items():   
    if marks > highest:       
        highest = marks      
        topper = name
        print("Topper:", topper)
        print("Marks:", highest)






'''Merge two dictionaries and add common values.
If a key exists in both dictionaries, add their values instead of overwriting them.'''
d1 = {"a": 10, "b": 20, "c": 30}
d2 = {"b": 15, "c": 25, "d": 40}



result = d1.copy()
for key, value in d2.items():  
result[key] = result.get(key, 0) + value
print(result)



'''Remove all keys having values below 50.'''

data = {"A": 75,    
        "B": 30,
        "C": 90, 
        "D": 45,
        "E": 60 }
result = {}
for key, value in data.items(): 
    if value >= 50:
    result[key] = value
print(result)


'''. Reverse a dictionary.
Convert the keys into values and values into keys.'''

data = {    "Python": 1,    "Java": 2,    "C++": 3}
result = {}
for key, value in data.items(): 
    result[value] = key
print(result)

'''Find duplicate values in a dictionary.'''

data = {    "A": 100,    "B": 200,    "C": 100,    "D": 300,    "E": 200}
values = list(data.values())
duplicates = {}
for value in values:
    if values.count(value) > 1:    
        duplicates[value] = values.count(value)
        print(duplicates)


''' Count the frequency of each character in a string.'''
text = "programming"
frequency = {}

for char in text:   
    frequency[char] = frequency.get(char, 0) + 1
    print(frequency)

'''Sort a dictionary according to its values in descending order.'''

scores = {    "Aman": 78,    "Riya": 95,    "Karan": 82,    "Zoya": 99}

sorted_data = dict(    sorted(scores.items(), key=lambda x: x[1], reverse=True))
print(sorted_data)


'''Group students according to their marks.'''

students = {    "Aman": 85,    "Riya": 90,    "Karan": 85,    "Zoya": 90,    "Rahul": 75}
result = {}
for name, marks in students.items():   
    result.setdefault(marks, []).append(name)
    print(result)


'''Find the intersection of two dictionaries.
Find keys that exist in both dictionaries and retain only those having equal values.'''


d1 = {"a": 10, "b": 20, "c": 30}
d2 = {"a": 10, "b": 25, "c": 30, "d": 40}

result = {}
for key in d1:  
    if key in d2 and d1[key] == d2[key]:    
        result[key] = d1[key]
print(result)


'''Find the second-highest value in a dictionary without using max().'''


data = { "A": 45, "B": 89, "C": 76,"D": 95,"E": 89}

unique_values = list(set(data.values()))
unique_values.sort(reverse=True)
second_highest = unique_values[1]
print(second_highest)



'''Create a dictionary from two lists using zip().'''

names = ["Aman", "Riya", "Zoya", "Rahul"]
marks = [78, 89, 95, 82]
result = dict(zip(names, marks))
print(result)


'''Find the employee with the highest salary in each department.'''
employees = {    "Aman": {"department": "IT", "salary": 50000},  
                 "Riya": {"department": "HR", "salary": 45000},   
                 "Zoya": {"department": "IT", "salary": 75000},
                 "Rahul": {"department": "HR", "salary": 60000},    
                 "Karan": {"department": "Finance", "salary": 55000}
            }

result = {}
for name, details in employees.items():   
    dept = details["department"] 
    salary = details["salary"]    
        if dept not in result or salary > result[dept]["salary"]: 
            result[dept] = { "employee": name, "salary": salary} 
    print(result)

'''Flatten a nested dictionary.
Convert:
data = {"student":{"name": "Zoya", "marks": {"Python": 95, "SQL": 90}}}
Into:
{"student_name": "Zoya","student_marks_Python": 95,"student_marks_SQL": 90}'''



def flatten(dictionary, prefix=""):  
result = {}    
for key, value in dictionary.items():  
    new_key = prefix + "_" + key  if prefix else key     

if isinstance(value, dict):      
    result.update(flatten(value, new_key))    
else:          
result[new_key] = value   
return result

data = {"student": {"name": "Zoya", "marks": {"Python": 95, "SQL": 90 }}}
print(flatten(data))



'''Find the common elements and their frequencies in two lists using dictionaries.'''
list1 = [1, 2, 2, 3, 4, 4, 4]
list2 = [2, 2, 3, 4, 4, 5]


freq1 = {}
freq2 = {}
for num in list1:  
    freq1[num] = freq1.get(num, 0) + 1
for num in list2:   
    freq2[num] = freq2.get(num, 0) + 1
result = {}
for num in freq1: 
    if num in freq2:   
        result[num] = min(freq1[num], freq2[num])
        print(result)



'''Remove duplicate dictionaries from a list.'''

data = [ {"name": "Aman", "age": 22},  
         {"name": "Riya", "age": 23},  
         {"name": "Aman", "age": 22}, 
         {"name": "Zoya", "age": 24}  ]


result = []
seen = set()
for item in data: 
    key = tuple(sorted(item.items()))
if key not in seen:   
    seen.add(key)    
result.append(item)
print(result)


'''Find the top three students based on marks.
Do not use max().'''
students = {    "Aman": 78, 
                "Riya": 95, 
                "Zoya": 99,  
                "Rahul": 88,   
                "Karan": 92,   
                "Neha": 85       }



sorted_students = sorted( students.items(), key=lambda x: x[1],reverse=True)
    for name, marks in sorted_students[:3]:  
        print(name, marks)

'''Implement a simple inventory management system.
inventory = {    "Laptop": 10,    "Mouse": 25,    "Keyboard": 15}


Perform these operations:
1. Add 5 laptops.
2. Sell 10 mice.
3. Add 20 keyboards.
4. Remove products whose stock becomes zero.'''

inventory = {    "Laptop": 10,   
                 "Mouse": 25,  
                 "Keyboard": 15}

inventory["Laptop"] += 5
inventory["Mouse"] -= 10
inventory["Keyboard"] += 20
inventory = { item: stock   
              for item, stock in inventory.items()   
              if stock > 0  }
print(inventory)

'''Find the most frequently occurring word in a paragraph.'''
text = "python is easy python is powerful python is popular"


frequency = {}
words = text.split()
for word in words:  
    frequency[word] = frequency.get(word, 0) + 1
    most_common = ""
    highest = 0
    for word, count in frequency.items():  
        if count > highest:      
            highest = count    
            most_common = word
            print("Most common word:", most_common)
            print("Frequency:", highest)

'''Compare two nested dictionaries and identify changed values.'''
old_data = {    "Aman": {"age": 22, "salary": 30000},  
                "Riya": {"age": 23, "salary": 40000}   }
new_data = {    "Aman": {"age": 22, "salary": 35000},  
                "Riya": {"age": 24, "salary": 40000}   }



changes = {}
for person in old_data: 
    for key in old_data[person]:    
        old_value = old_data[person][key]    
        new_value = new_data[person][key]      
        if old_value != new_value:    
            if person not in changes:       
                changes[person] = {}        
                changes[person][key] = (old_value, new_value)
                print(changes)

'''Build a student result management system.
This is your final challenge.

Given:
students = {    "Aman": {        "Python": 85,        "SQL": 90,        "Excel": 75    }, 
                "Riya": {        "Python": 95,        "SQL": 88,        "Excel": 92    }, 
                "Zoya": {        "Python": 98,        "SQL": 96,        "Excel": 94    },
                "Rahul": {        "Python": 65,        "SQL": 70,        "Excel": 80   } }


Perform the following:
1. Calculate the total marks of each student.
2. Calculate their average marks.
3. Identify the topper.
4. Identify students whose average is above 85.
5. Find the highest-scoring student in each subject.'''


students = {    "Aman": {"Python": 85, "SQL": 90, "Excel": 75},  
                "Riya": {"Python": 95, "SQL": 88, "Excel": 92},  
                "Zoya": {"Python": 98, "SQL": 96, "Excel": 94},  
                "Rahul": {"Python": 65, "SQL": 70, "Excel": 80}}
result = {}
for name, subjects in students.items():  
    total = sum(subjects.values())  
    average = total / len(subjects) 
    result[name] = { "total": total, "average": average    }
    print("Student Results:")
    print(result)




















