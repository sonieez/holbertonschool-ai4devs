## Bug 1 - bug1.py
**AI Diagnosis**: The loop skips the last score because of len(scores) - 1.
**Suggested Fix**: Change range(len(scores) - 1) to range(len(scores)).
**Alternative Fixes Tested**: Use for score in scores:.
**Result**: Fix works. Correct average: 85.

## Bug 2 - bug2.js
**AI Diagnosis**: The function subtracts 10 instead of calculating 10% of the price.
**Suggested Fix**: Change to price - (price * discountPercent / 100).
**Alternative Fixes Tested**: Calculate the discount amount separately.
**Result**: Fix works. Final price: 180.

## Bug 3 - bug3.py
**AI Diagnosis**: The function divides by zero when no products match the category.
**Suggested Fix**: Add a check: if count == 0: return 0.
**Alternative Fixes Tested**: Return None or raise a ValueError.
**Result**: Fix works. No more division-by-zero error.

## Bug 4 - bug4.js
**AI Diagnosis**: The if statement is missing a closing parenthesis.
**Suggested Fix**: Change if (num % 2 === 0 { to if (num % 2 === 0) {.
**Alternative Fixes Tested**: None.
**Result**: Fix works. Output: 2.

## Bug 5 - bug5.c
**AI Diagnosis**: Integer division removes the decimal part of the result.
**Suggested Fix**: Change sum / 4 to (double)sum / 4.
**Alternative Fixes Tested**: Use sum / 4.0.
**Result**: Fix works. Output: Average: 2.50.
