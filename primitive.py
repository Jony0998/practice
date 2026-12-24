print("====== number =======")

# In Python, variable is named reference!

count = 100
count_type = type(count)
print(f"count: {count}, count_type: {count_type}")

result1 = count.bit_count()  # method
result2 = count.numerator  # state
print(result1, result2)
