print("====== number =======")

# In Python, variable is named reference!

count = 100
count_type = type(count)
print(f"count: {count}, count_type: {count_type}")

result1 = count.bit_count()  # method
result2 = count.numerator  # state
print(result1, result2)


print("====== string =======")
# METHODS > str.upper(), str.lower(), str.replace()

course = "Python Programming"
result = type(course)
print(f"result (1): {result}")

result = course.title()  # method
print(f"result (2): {result}")

result = course.upper()  # method
print(f"result (3): {result}")

result = course.replace("Python", "Java")  # method
print(f"result (4): {result}")
