# Dunder  __builtin__,  __init__.

message = "PYTHON: Everything is object!"
print(message)
result = type(message)
print("result:", result)

''' In Python, there are builtin tools:
TYPES > int, float, str, list, dict, tuple, set, bool, complex
FUNCTIONS > print(), input(), len(), type(), range(), sum(), min(), max()
CONSTANTS > True, False, None
'''
print(dir(__builtins__))
