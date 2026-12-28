## Bug Report - bug1.py
- **Summary**: Off-by-one error when calculating the average.
- **Root Cause**: `range(len(scores) - 1)` skipped the last element.
- **Resolution**: AI suggestion: `range(len(scores))`. Manual edits: none.
- **Lesson Learned**: Check the first and last iterations of a loop.

## Bug Report - bug2.js
- **Summary**: Discount was calculated incorrectly.
- **Root Cause**: `price - discountPercent` treated a percentage as a fixed amount.
- **Resolution**: AI suggestion: `price - (price * discountPercent) / 100`. Manual edits: none.
- **Lesson Learned**: Check results with values calculated by hand.

## Bug Report - bug3.py
- **Summary**: Crash on a category with no products.
- **Root Cause**: `total / count` divided by zero when `count` was 0.
- **Resolution**: AI suggestion: return 0 if `count == 0`. Manual edits: none.
- **Lesson Learned**: Handle empty inputs before dividing.

## Bug Report - bug4.js
- **Summary**: Script did not run due to a syntax error.
- **Root Cause**: Missing `)` in `if (num % 2 === 0 {`.
- **Resolution**: AI suggestion: `if (num % 2 === 0) {`. Manual edits: none.
- **Lesson Learned**: Read the line number in the error message and check brackets.

## Bug Report - bug5.c
- **Summary**: Average lost its decimal part.
- **Root Cause**: `sum / 4` performed integer division.
- **Resolution**: AI suggestion: `sum / 4.0`. Manual edits: none.
- **Lesson Learned**: Assigning to a `double` does not stop integer division.
