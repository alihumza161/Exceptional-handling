
try:
    num = 10
    res = num / 0
except ZeroDivisionError:
    print("ArithmeticException: Division by zero isn’t allowed.")
finally:
    print("Arithmetic test done ✅\n")


try:
    text = None
    print(len(text))
except TypeError:
    print("NullPointerException: Tried to access something that doesn’t exist.")
finally:
    print("Null pointer test done ✅\n")


try:
    value = int("abc")
except ValueError:
    print("NumberFormatException: Invalid number format conversion.")
finally:
    print("Number format test done ✅\n")


try:
    arr = [1, 2, 3]
    print(arr[5])
except IndexError:
    print("ArrayIndexOutOfBoundsException: Index doesn’t exist in the list.")
finally:
    print("Array index test done ✅\n")
