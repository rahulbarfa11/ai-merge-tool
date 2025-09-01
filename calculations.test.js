// calculations.test.js
const { add, subtract, multiply, divide } = require("./calculations");

describe("Calculation Functions", () => {
  test("add() should return correct sum", () => {
    expect(add(2, 3)).toBe(5);
    expect(add(-1, 1)).toBe(0);
  });

  test("subtract() should return correct difference", () => {
    expect(subtract(5, 3)).toBe(2);
    expect(subtract(0, 3)).toBe(-3);
  });

  test("multiply() should return correct product", () => {
    expect(multiply(2, 3)).toBe(6);
    expect(multiply(-2, 3)).toBe(-6);
  });

  test("divide() should return correct quotient", () => {
    expect(divide(6, 3)).toBe(2);
    expect(divide(7, 2)).toBe(3.5);
  });

  test("divide() should throw error when dividing by zero", () => {
    expect(() => divide(5, 0)).toThrow("Division by zero is not allowed");
  });
});
