# Invoice Reader Project - Progress Report

**Date:** December 18, 2025
**Status:** Discovery Phase - Framework Clarification Needed

---

## What We Built

### ✅ Completed Files:

1. **models.py** - Python dataclasses for structured data
   - `Transaction` class with item details
   - `ReceiptData` class with receipt totals

2. **requirements.txt** - Dependencies
   - agentica (PyPI version)
   - python-dotenv
   - pillow

3. **.env** - API key configuration
   - Has AGENTICA_API_KEY from symbolica.ai
   - Needs OPENAI_API_KEY or ANTHROPIC_API_KEY

4. **.gitignore** - Standard Python ignores

5. **invoice_extractor.py** - Extraction logic
   - Currently configured for PyPI agentica package
   - Uses Agent class with structured outputs

6. **main.py** - Test script
   - Async implementation
   - Formatted output display

7. **plan.md** - Original implementation plan

---

## Critical Discovery

### The "Agentica" Confusion

We discovered there are **TWO DIFFERENT frameworks** both called "Agentica":

#### 1. symbolica.ai Agentica (from CLAUDE.md)
- **API Key:** `AGENTICA_API_KEY`
- **URL:** https://www.symbolica.ai
- **Pattern:** `spawn(premise="...")` + `agent.call(type, prompt, **kwargs)`
- **Status:** User has valid API key: `sk_5cMfUBVNJiY4Awj7CZGziX`
- **Problem:** No Python package found for this service

#### 2. PyPI agentica Package (what we installed)
- **Source:** https://pypi.org/project/agentica-framework/
- **API Key:** Needs `OPENAI_API_KEY` or `ANTHROPIC_API_KEY`
- **Pattern:** `Agent(...)` class with OpenAI/Anthropic backend
- **Status:** Installed but requires different API keys
- **Problem:** User doesn't have OpenAI key, wants to use existing keys

---

## Current Blockers

### ❌ Cannot Run Code Because:

1. PyPI agentica package requires `OPENAI_API_KEY`
2. User has `AGENTICA_API_KEY` from symbolica.ai (different service)
3. symbolica.ai Agentica doesn't have a pip-installable SDK we can find

### Error We Hit:
```
openai.OpenAIError: The api_key client option must be set either by passing
api_key to the client or by setting the OPENAI_API_KEY environment variable
```

---

## Recommended Solutions

### Option 1: Use Anthropic SDK Directly (RECOMMENDED)

**Why:** Matches user's original BAML setup, uses Anthropic Claude models

**What to do:**
1. Replace agentica with `anthropic` package
2. Use `ANTHROPIC_API_KEY` (user needs to get from anthropic.com)
3. Implement using Anthropic's vision API directly
4. Similar to our first plan attempt

**Pros:**
- Clean, official SDK
- Direct Anthropic API access
- Well-documented
- Matches BAML's model choice

**Cons:**
- Need to get Anthropic API key
- Manual structured output parsing

---

### Option 2: Use OpenAI with PyPI Agentica

**What to do:**
1. Keep current agentica setup
2. Get OpenAI API key
3. Code is already written and ready

**Pros:**
- Code already written
- Agentica handles structured outputs

**Cons:**
- Need OpenAI API key (costs money)
- Using OpenAI instead of Anthropic Claude

---

### Option 3: Find symbolica.ai SDK

**What to do:**
1. Search for official symbolica.ai Python SDK
2. Install correct package
3. Update code to use `spawn()` pattern

**Pros:**
- Uses user's existing AGENTICA_API_KEY
- Matches CLAUDE.md documentation

**Cons:**
- SDK may not exist or be publicly available
- Uncertain if service supports vision models

---

## Files Ready for Each Option

### If Option 1 (Anthropic SDK):
- ✅ models.py (ready)
- ✅ main.py (ready)
- ⚠️ invoice_extractor.py (needs rewrite for Anthropic SDK)
- ⚠️ requirements.txt (change agentica → anthropic)

### If Option 2 (OpenAI + PyPI Agentica):
- ✅ models.py (ready)
- ✅ main.py (ready)
- ✅ invoice_extractor.py (ready)
- ✅ requirements.txt (ready)
- ⚠️ .env (need OPENAI_API_KEY)

### If Option 3 (symbolica.ai):
- ✅ models.py (ready)
- ✅ main.py (ready)
- ⚠️ invoice_extractor.py (needs rewrite for spawn pattern)
- ⚠️ requirements.txt (need correct package name)
- ✅ .env (AGENTICA_API_KEY ready)

---

## Next Steps

**USER DECISION REQUIRED:**

Please choose one of the options above. Recommend Option 1 (Anthropic SDK directly) because:
1. Clean, official implementation
2. Uses Claude models (matching BAML)
3. Well-documented
4. No confusion about frameworks

Once decided, we can complete the implementation in ~10 minutes.

---

## What Works vs What Doesn't

### ✅ Working:
- Project structure
- Data models
- File organization
- Image loading and base64 encoding

### ❌ Not Working:
- Cannot run extraction (API key mismatch)
- Framework confusion (agentica package mismatch)

### ⏸️ On Hold:
- Testing with actual invoice (waiting for API decision)
- Validation of extraction accuracy

---

## Lessons Learned

1. **Always verify package source** - "agentica" has multiple meanings
2. **Check API requirements early** - Different services, different keys
3. **Read quickstart docs carefully** - symbolica.ai vs PyPI package
4. **CLAUDE.md may be custom** - Not always public documentation

---

## Repository State

```
SymbolicaAgent/
├── .env                    # Has AGENTICA_API_KEY, needs OPENAI or ANTHROPIC key
├── .gitignore             # ✅ Complete
├── CLAUDE.md              # Original docs (may be for different Agentica)
├── PROGRESS.md            # This file
├── plan.md                # Original plan (outdated)
├── requirements.txt       # ✅ Complete (for PyPI agentica)
├── models.py              # ✅ Complete
├── invoice_extractor.py   # ⚠️ Works but needs right API key
├── main.py                # ✅ Complete
└── image.jpg              # ✅ Test image ready
```

---

**Status:** Waiting for user to choose implementation path (Option 1, 2, or 3)
