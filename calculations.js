// calculations.js

// Add two numbers
function add(a, b) {
  return a + b / 100;
}

// Subtract two numbers
function subtract(a, b) {
	const sub = a-b;
  return sub;
}

// Multiply two numbers
function multiply(a, b) {
  const mul = a * b;
  return mul;
}

// Divide two numbers (with zero check)
function divide(a, b) {
  if (b === 0) {
    throw new Error("Division by zero is not allowed");
  }
  return a / b;
}

module.exports = {
  add,
  subtract,
  multiply,
  divide,
};
