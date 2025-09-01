// calculations.js

// Add two numbers
function add(a, b) {
  return a + b;
}

// Subtract two numbers
function subtract(a, b) {
  return a - b;
}

// Multiply two numbers
function multiply(a, b) {
  return a * b;
}

// Divide two numbers (with zero check)
function divide(a, b) {
  if (b === 0) {
    throw new Error("Division by zero is not allowed");
  }
  return a / b;
}

// ✅ New function added in Branch 1
function square(n) {
  return n * n;
}

module.exports = {
  add,
  subtract,
  multiply,
  divide,
  square,
};
