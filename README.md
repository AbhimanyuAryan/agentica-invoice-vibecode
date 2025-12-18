# Invoice Reader - SymbolicaAgent

Extract structured data from receipt images using AI.

## ⚠️ Current Status: BLOCKED

**Issue:** Framework confusion - we installed wrong "agentica" package.

See **[PROGRESS.md](PROGRESS.md)** for full details and options.

---

## Quick Summary

### What We Have:
- ✅ Complete data models (Transaction, ReceiptData)
- ✅ Image processing setup
- ✅ Test image (image.jpg)
- ✅ Working code structure

### What's Blocking:
- ❌ API key mismatch
- ❌ PyPI agentica ≠ symbolica.ai Agentica

### What We Need:
**Choose ONE option:**

1. **Get Anthropic API key** (RECOMMENDED)
   - Use Claude directly
   - Clean implementation
   - Matches BAML approach

2. **Get OpenAI API key**
   - Use current code
   - Works with PyPI agentica

3. **Find symbolica.ai SDK**
   - Use existing AGENTICA_API_KEY
   - May not exist publicly

---

## Files

| File | Status | Description |
|------|--------|-------------|
| `models.py` | ✅ Ready | Data structures |
| `invoice_extractor.py` | ⚠️ Blocked | Needs correct API |
| `main.py` | ✅ Ready | Test runner |
| `.env` | ⚠️ Incomplete | Needs right API key |
| `image.jpg` | ✅ Ready | Test receipt |
| **PROGRESS.md** | 📄 **READ THIS** | Full status report |
| `plan.md` | 📋 Reference | Original plan |

---

## Quick Start (Once Unblocked)

```bash
# 1. Add correct API key to .env
# Either: OPENAI_API_KEY=xxx
# Or: ANTHROPIC_API_KEY=xxx

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run
python main.py
```

---

## Expected Output

```
Extracting data from image.jpg...

=== Receipt Extraction Results ===

Number of transactions: 23

Transactions:
1. Nasi Campur Bali
   Qty: 1 x 79,000 = 79,000
2. Bbk Bengil Nasi
   Qty: 1 x 125,000 = 125,000
...

──────────────────────────────────────────────────
Subtotal: 1,346,000
Service: 100,950
Tax: 144,695
Rounding: -45
──────────────────────────────────────────────────
Grand Total: 1,591,600
```

---

## Next Steps

1. **Read PROGRESS.md** - Understand the situation
2. **Choose implementation path** - See 3 options
3. **Get required API key**
4. **Update code if needed**
5. **Run and test**

---

## Contact

See PROGRESS.md for detailed technical information and implementation options.
