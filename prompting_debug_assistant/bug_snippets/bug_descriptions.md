## Bug 1 - bug1.py
**Intended Behavior**: Return the average of all scores.
**Issue Type**: Off-by-one error.
**Notes**: The loop skips the last element, sp the result is 60.0 instead of 85.0.

## Bug 2 - bug2.js
**Intended Behavior**: Apply a percentage discount to a price.
**Issue Type**: Logical error.
**Notes**: Prints 190 instead of 180.

## Bug 3 - bug3.py
**Intended Behavior**: Return the average price of a category, or 0 if it has no products.
**Issue Type**: Runtime exception.
**Notes**: Crashes with ZeroDivisionError for an empty category.

## Bug 4 - bug4.js
**Intended Behavior**: Count the even numbers in an array.
**Issue Type**: Syntax error.
**Notes**: The script does not run; the expected output is 2.

## Bug 5 - bug5.c
**Intended Behavior**: Print the average of the numbers.
**Issue Type**: Misuse of data types.
**Notes**: Prints 2.00 instead of 2.50.
