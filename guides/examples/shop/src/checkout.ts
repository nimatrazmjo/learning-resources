import { findProduct } from "./catalog.ts";

export type CartLine = { sku: string; quantity: number };
export type Receipt = { totalCents: number };

export function checkout(cart: readonly CartLine[]): Receipt {
  if (cart.length === 0) throw new Error("Cart is empty");

  let totalCents = 0;
  for (const { sku, quantity } of cart) {
    if (!Number.isInteger(quantity) || quantity < 1) {
      throw new Error(`Invalid quantity for ${sku}: ${quantity}`);
    }
    totalCents += findProduct(sku).priceCents * quantity;
  }
  return { totalCents };
}
