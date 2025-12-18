# Invoice Reader with Agentica Framework

## Overview
Build an invoice/receipt reader app using the official Agentica framework from symbolica.ai that extracts structured data from invoice images (like image.jpg). This uses Agentica's `spawn()` pattern with your AGENTICA_API_KEY. Replicates your BAML implementation pattern.

**API Key Note:** Uses official Agentica API from symbolica.ai. Get your key from [symbolica.ai/login](https://www.symbolica.ai/login).

## Implementation Strategy

This was implemented in 3 phases:
- **Phase 1**: Project setup and data models ✅
- **Phase 2**: Core extraction function with spawn() ✅
- **Phase 3**: Testing and validation ✅

---

## Phase 1: Project Setup and Data Models ✅

### Goals:
1. Set up Python environment with dependencies
2. Configure API key
3. Create data structure classes

### 1.1 Project Setup

**Files created:**
- `.env` - Environment configuration with Agentica API key
- `requirements.txt` - Python dependencies
- `.gitignore` - Exclude sensitive files

**Environment variables:**
```
AGENTICA_API_KEY=your_agentica_key_here
```

Get your key from [symbolica.ai/login](https://www.symbolica.ai/login)

**Dependencies:**
```
agentica
python-dotenv
pillow
```

### 1.2 .gitignore

```
.env
__pycache__/
*.pyc
*.log
```

### 1.3 Data Models (`models.py`)

Python dataclasses matching the BAML structure:

```python
from dataclasses import dataclass
from typing import Optional

@dataclass
class Transaction:
    item_name: str
    quantity: int
    unit_price: float
    unit_discount: Optional[float]
    total_price: float

@dataclass
class ReceiptData:
    transactions: list[Transaction]
    subtotal: Optional[float]
    service_charge: Optional[float]
    tax: Optional[float]
    rounding: Optional[float]
    discount_on_total: Optional[float]
    grand_total: float
```

**Files created in Phase 1:**
- ✅ D:\MIND\SymbolicaAgent\requirements.txt
- ✅ D:\MIND\SymbolicaAgent\.env
- ✅ D:\MIND\SymbolicaAgent\.gitignore
- ✅ D:\MIND\SymbolicaAgent\models.py

---

## Phase 2: Core Extraction Function ✅

### Goals:
1. Implement the invoice extractor with spawn()
2. Handle vision input properly
3. Use official Agentica API

### 2.1 Invoice Extractor (`invoice_extractor.py`)

**Implementation using official Agentica pattern:**

```python
import os
from agentica import spawn
from models import ReceiptData, Transaction
from PIL import Image
from dotenv import load_dotenv

load_dotenv()

async def extract_receipt_data(image_path: str) -> ReceiptData:
    """
    Extract structured transaction data from a receipt image using Agentica.
    """
    # Create an agent specialized in receipt extraction
    agent = await spawn(premise="You are an expert at extracting structured data from receipt images.")

    # Load the image
    image = Image.open(image_path)

    # Craft the extraction prompt
    prompt = """Analyze this receipt image and extract all transaction details.

For each item on the receipt, extract:
- item_name: The name/description of the item
- quantity: How many of this item were purchased
- unit_price: The price per individual item (calculate from total_price / quantity if needed)
- unit_discount: Any discount applied to the unit price (None if not present)
- total_price: The total price for this line item

Also extract the receipt totals:
- subtotal: The subtotal before additional charges (None if not present)
- service_charge: Any service fees (None if not present)
- tax: Tax amount (None if not present, may be labeled as PB1, VAT, etc.)
- rounding: Any rounding adjustments (None if not present)
- discount_on_total: Any discount applied to the grand total (None if not present)
- grand_total: The final total amount

Be precise with numbers and ensure all calculations are accurate."""

    # Call the agent with the image
    result = await agent.call(ReceiptData, prompt, receipt_image=image)

    return result
```

**How it works:**
1. `spawn()` creates an agent with a specialized premise
2. Load the image using PIL
3. Pass the return type as first argument to `agent.call()`
4. Pass the prompt as second argument
5. Pass the image as a keyword argument
6. Agentica automatically structures the output to match ReceiptData

**Files created in Phase 2:**
- ✅ D:\MIND\SymbolicaAgent\invoice_extractor.py

---

## Phase 3: Testing and Validation ✅

### Goals:
1. Create test script to run extraction
2. Validate against image.jpg
3. Verify output accuracy

### 3.1 Main Script (`main.py`)

Test implementation with async/await:

```python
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
```

### 3.2 Run and Validate

Execute the test:
```bash
python main.py
```

**Expected output:**
- 23 transactions extracted from image.jpg
- Subtotal: 1,346,000
- Service: 100,950
- Tax (PB1): 144,695
- Rounding: -45
- Grand Total: 1,591,600

**Files created in Phase 3:**
- ✅ D:\MIND\SymbolicaAgent\main.py

### 3.3 Optional Enhancements (Future)

After basic extraction works:
- Add error handling for API failures
- Support multiple image formats (PNG, JPEG, PDF)
- Batch processing for multiple receipts
- Export to CSV or database
- Add validation to ensure totals match mathematically

---

## Summary: Implementation Phases

| Phase | Focus | Files Created | Status |
|-------|-------|---------------|--------|
| **Phase 1** | Setup & Models | `.env`, `requirements.txt`, `.gitignore`, `models.py` | ✅ Complete |
| **Phase 2** | Extraction Logic | `invoice_extractor.py` | ✅ Complete |
| **Phase 3** | Testing | `main.py` | ✅ Complete |

### All Files Created:

1. ✅ **D:\MIND\SymbolicaAgent\.env** - AGENTICA_API_KEY configuration
2. ✅ **D:\MIND\SymbolicaAgent\requirements.txt** - agentica, python-dotenv, pillow
3. ✅ **D:\MIND\SymbolicaAgent\.gitignore** - Exclude sensitive files
4. ✅ **D:\MIND\SymbolicaAgent\models.py** - Transaction & ReceiptData dataclasses
5. ✅ **D:\MIND\SymbolicaAgent\invoice_extractor.py** - spawn() extraction function
6. ✅ **D:\MIND\SymbolicaAgent\main.py** - Async test script

## Key Differences: BAML → Agentica

| Aspect | BAML | Agentica (Official) |
|--------|------|---------------------|
| Function Definition | `function ExtractReceiptTransactions(...)` | `spawn()` + `agent.call()` |
| Type System | Custom BAML classes | Python `@dataclass` |
| API Key | Azure OpenAI key | AGENTICA_API_KEY from symbolica.ai |
| Prompt | `prompt #"..."#` block | String passed to `agent.call()` |
| Image Handling | `image` type parameter | `Image.Image` passed as kwarg |
| Execution | Synchronous | Async with `await` |
| Testing | `test` blocks in .baml | Standard Python script with `asyncio.run()` |
| Return Type | Auto-parsed | Passed as first arg to `agent.call(type, prompt, ...)` |
| Agent Creation | Implicit | Explicit with `await spawn(premise="...")` |

---

## Getting Started

### Prerequisites:
1. Get API key from [symbolica.ai/login](https://www.symbolica.ai/login)
2. Have Python 3.8+ installed

### Setup and Run:

```bash
# 1. Add your API key to .env
# Edit .env and set:
AGENTICA_API_KEY=your_actual_key

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the extraction
python main.py

# Expected: All 23 transactions extracted, Grand Total: 1,591,600
```

---

## Project Structure

```
SymbolicaAgent/
├── .env                    # API key configuration
├── .gitignore             # Git ignore rules
├── requirements.txt       # Python dependencies
├── models.py              # Data models (Transaction, ReceiptData)
├── invoice_extractor.py   # Main extraction logic with spawn()
├── main.py                # Test script
├── image.jpg              # Sample receipt image
├── CLAUDE.md             # Agentica framework documentation
└── plan.md               # This file
```

## Notes

- Uses official Agentica from symbolica.ai
- Follows `spawn()` + `agent.call()` pattern from quickstart docs
- All functions are async
- Images passed as PIL Image objects via keyword arguments
- Return type specified as first argument to `agent.call()`

---

## ⚠️ IMPORTANT UPDATE (Dec 18, 2025)

**DISCOVERY: Framework Mismatch**

The "Agentica" in CLAUDE.md (symbolica.ai) is DIFFERENT from PyPI agentica package.

- **symbolica.ai Agentica:** Uses AGENTICA_API_KEY, has spawn() pattern
- **PyPI agentica:** Uses OPENAI_API_KEY or ANTHROPIC_API_KEY, has Agent class

**Current Status:** All code created but cannot run - need correct API keys. See PROGRESS.md for details.
