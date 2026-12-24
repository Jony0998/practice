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


print("====== boolean =======")
# functions > bool(), type(), input(), print()

y = input("Give your value: y")
print("y:", y)

result = y.isnumeric()  # method
print(f"the value is numeric: {result}")

# TRUTHY vs FALSY
# TRUTHY > True, 1, -100
# FALSY > False, 0, "", None

test_falsy = "" or None or False or 0
print(f"test_falsy: bool(test_falsy): {bool(test_falsy)}")

test_truthy = True or 1 or -100
print(f"test_truthy: bool(test_truthy): {bool(test_truthy)}")
