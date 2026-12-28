#!/usr/bin/env node
function countEven(numbers) {
  let count = 0;

  for (const num of numbers) {
    if (num % 2 === 0) {
      count++;
    }
  }

  return count;
}

console.log(countEven([1, 2, 3, 4]));
