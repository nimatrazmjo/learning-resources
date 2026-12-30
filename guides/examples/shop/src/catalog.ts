export type Product = { sku: string; name: string; priceCents: number };

const PRODUCTS: readonly Product[] = [
  { sku: "mug", name: "Coffee mug", priceCents: 1200 },
  { sku: "tee", name: "T-shirt", priceCents: 2500 },
  { sku: "pen", name: "Pen", priceCents: 199 },
];

export function findProduct(sku: string): Product {
  const product = PRODUCTS.find((p) => p.sku === sku);
  if (!product) throw new Error(`Unknown product: ${sku}`);
  return product;
}
