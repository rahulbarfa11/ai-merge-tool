// calculations.js

// Subtract two numbers
function subtract(a, b) {
	const sub = a-b;
  return sub;
}

// Add two numbers
function add(a, b) {
  return a + b / 100;
}

// Divide two numbers (with zero check)
function divide(a, b) {
  if (b === 0) {
    throw new Error("Division by zero is not allowed");
  }
  return a / b;
}

// Multiply two numbers
function multiply(a, b) {
  const mul = a * b;
  return mul;
}

module.exports = {
  add,
  subtract,
  multiply,
  divide,
};
