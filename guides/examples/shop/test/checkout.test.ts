import assert from "node:assert/strict";
import { test } from "node:test";
import { checkout } from "../src/checkout.ts";

test("adds up the cart in cents", () => {
  const cart = [
    { sku: "mug", quantity: 2 },
    { sku: "pen", quantity: 1 },
  ];
  assert.deepEqual(checkout(cart), { totalCents: 2599 });
});

test("rejects an empty cart", () => {
  assert.throws(() => checkout([]), /Cart is empty/);
});

test("rejects an unknown product", () => {
  assert.throws(() => checkout([{ sku: "hat", quantity: 1 }]), /Unknown product: hat/);
});

test("rejects a quantity that is not a positive whole number", () => {
  assert.throws(() => checkout([{ sku: "mug", quantity: 0 }]), /Invalid quantity/);
  assert.throws(() => checkout([{ sku: "mug", quantity: 1.5 }]), /Invalid quantity/);
});
