function getFinalPrice(price, discountPercent) {
  const finalPrice = price - discountPercent;
  return finalPrice;
}

const price = 200;
const discount = 10;
const result = getFinalPrice(price, discount);

console.log("Final price:", result);
