import asyncio
from invoice_extractor import extract_receipt_data

async def main():
    # Extract data from invoice
    print("Extracting data from image.jpg...")
    result = await extract_receipt_data("image.jpg")

    # Display results
    print("\n=== Receipt Extraction Results ===\n")
    print(f"Number of transactions: {len(result.transactions)}\n")

    print("Transactions:")
    for i, txn in enumerate(result.transactions, 1):
        discount_str = f" (discount: {txn.unit_discount})" if txn.unit_discount else ""
        print(f"{i}. {txn.item_name}")
        print(f"   Qty: {txn.quantity} x {txn.unit_price:,.0f}{discount_str} = {txn.total_price:,.0f}")

    print(f"\n{'─' * 50}")
    if result.subtotal:
        print(f"Subtotal: {result.subtotal:,.0f}")
    if result.service_charge:
        print(f"Service: {result.service_charge:,.0f}")
    if result.tax:
        print(f"Tax: {result.tax:,.0f}")
    if result.rounding:
        print(f"Rounding: {result.rounding:,.0f}")
    if result.discount_on_total:
        print(f"Discount: {result.discount_on_total:,.0f}")
    print(f"{'─' * 50}")
    print(f"Grand Total: {result.grand_total:,.0f}")

if __name__ == "__main__":
    asyncio.run(main())
