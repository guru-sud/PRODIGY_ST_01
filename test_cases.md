# Calculator Application - Test Cases 🧮

## Overview
This document contains detailed test cases for a simple calculator application that performs addition, subtraction, multiplication, and division operations.

---

## ✅ VALID INPUT TEST CASES

---

### TC-001: Addition of Two Positive Numbers
| Field | Details |
|-------|---------|
| **Test Case ID** | TC-001 |
| **Test Description** | Verify addition of two positive integers |
| **Preconditions** | Calculator app is open and ready |
| **Test Steps** | 1. Enter `5` 2. Click `+` operator 3. Enter `3` 4. Click `=` |
| **Expected Result** | Display shows `8` |
| **Status** | ✅ Pass |

---

### TC-002: Addition of Two Negative Numbers
| Field | Details |
|-------|---------|
| **Test Case ID** | TC-002 |
| **Test Description** | Verify addition of two negative integers |
| **Preconditions** | Calculator app is open and ready |
| **Test Steps** | 1. Enter `-5` 2. Click `+` operator 3. Enter `-3` 4. Click `=` |
| **Expected Result** | Display shows `-8` |
| **Status** | ✅ Pass |

---

### TC-003: Addition of Decimal Numbers
| Field | Details |
|-------|---------|
| **Test Case ID** | TC-003 |
| **Test Description** | Verify addition of decimal numbers |
| **Preconditions** | Calculator app is open and ready |
| **Test Steps** | 1. Enter `1.5` 2. Click `+` operator 3. Enter `2.3` 4. Click `=` |
| **Expected Result** | Display shows `3.8` |
| **Status** | ✅ Pass |

---

### TC-004: Subtraction of Two Positive Numbers
| Field | Details |
|-------|---------|
| **Test Case ID** | TC-004 |
| **Test Description** | Verify subtraction of two positive integers |
| **Preconditions** | Calculator app is open and ready |
| **Test Steps** | 1. Enter `10` 2. Click `-` operator 3. Enter `4` 4. Click `=` |
| **Expected Result** | Display shows `6` |
| **Status** | ✅ Pass |

---

### TC-005: Subtraction Resulting in Negative Number
| Field | Details |
|-------|---------|
| **Test Case ID** | TC-005 |
| **Test Description** | Verify subtraction when result is negative |
| **Preconditions** | Calculator app is open and ready |
| **Test Steps** | 1. Enter `3` 2. Click `-` operator 3. Enter `7` 4. Click `=` |
| **Expected Result** | Display shows `-4` |
| **Status** | ✅ Pass |

---

### TC-006: Multiplication of Two Positive Numbers
| Field | Details |
|-------|---------|
| **Test Case ID** | TC-006 |
| **Test Description** | Verify multiplication of two positive integers |
| **Preconditions** | Calculator app is open and ready |
| **Test Steps** | 1. Enter `6` 2. Click `×` operator 3. Enter `7` 4. Click `=` |
| **Expected Result** | Display shows `42` |
| **Status** | ✅ Pass |

---

### TC-007: Multiplication of Positive and Negative Number
| Field | Details |
|-------|---------|
| **Test Case ID** | TC-007 |
| **Test Description** | Verify multiplication of positive and negative integers |
| **Preconditions** | Calculator app is open and ready |
| **Test Steps** | 1. Enter `6` 2. Click `×` operator 3. Enter `-3` 4. Click `=` |
| **Expected Result** | Display shows `-18` |
| **Status** | ✅ Pass |

---

### TC-008: Multiplication by Zero
| Field | Details |
|-------|---------|
| **Test Case ID** | TC-008 |
| **Test Description** | Verify multiplication by zero |
| **Preconditions** | Calculator app is open and ready |
| **Test Steps** | 1. Enter `99` 2. Click `×` operator 3. Enter `0` 4. Click `=` |
| **Expected Result** | Display shows `0` |
| **Status** | ✅ Pass |

---

### TC-009: Division of Two Positive Numbers
| Field | Details |
|-------|---------|
| **Test Case ID** | TC-009 |
| **Test Description** | Verify division of two positive integers |
| **Preconditions** | Calculator app is open and ready |
| **Test Steps** | 1. Enter `20` 2. Click `÷` operator 3. Enter `4` 4. Click `=` |
| **Expected Result** | Display shows `5` |
| **Status** | ✅ Pass |

---

### TC-010: Division Resulting in Decimal
| Field | Details |
|-------|---------|
| **Test Case ID** | TC-010 |
| **Test Description** | Verify division resulting in decimal number |
| **Preconditions** | Calculator app is open and ready |
| **Test Steps** | 1. Enter `10` 2. Click `÷` operator 3. Enter `3` 4. Click `=` |
| **Expected Result** | Display shows `3.333...` |
| **Status** | ✅ Pass |

---

### TC-011: BODMAS - Complex Expression
| Field | Details |
|-------|---------|
| **Test Case ID** | TC-011 |
| **Test Description** | Verify BODMAS order of operations |
| **Preconditions** | Calculator app is open and ready |
| **Test Steps** | 1. Enter `2 + 3 × 4` 2. Click `=` |
| **Expected Result** | Display shows `14` (multiplication before addition) |
| **Status** | ✅ Pass |

---

### TC-012: Addition of Zero
| Field | Details |
|-------|---------|
| **Test Case ID** | TC-012 |
| **Test Description** | Verify adding zero does not change value |
| **Preconditions** | Calculator app is open and ready |
| **Test Steps** | 1. Enter `42` 2. Click `+` operator 3. Enter `0` 4. Click `=` |
| **Expected Result** | Display shows `42` |
| **Status** | ✅ Pass |

---

### TC-013: Large Number Addition
| Field | Details |
|-------|---------|
| **Test Case ID** | TC-013 |
| **Test Description** | Verify addition with large numbers |
| **Preconditions** | Calculator app is open and ready |
| **Test Steps** | 1. Enter `999999` 2. Click `+` operator 3. Enter `1` 4. Click `=` |
| **Expected Result** | Display shows `1000000` |
| **Status** | ✅ Pass |

---

## ❌ INVALID INPUT TEST CASES

---

### TC-014: Division by Zero
| Field | Details |
|-------|---------|
| **Test Case ID** | TC-014 |
| **Test Description** | Verify error handling when dividing by zero |
| **Preconditions** | Calculator app is open and ready |
| **Test Steps** | 1. Enter `10` 2. Click `÷` operator 3. Enter `0` 4. Click `=` |
| **Expected Result** | Display shows `Error` or `Cannot divide by zero` |
| **Status** | ✅ Pass |

---

### TC-015: Non-Numeric Input
| Field | Details |
|-------|---------|
| **Test Case ID** | TC-015 |
| **Test Description** | Verify calculator rejects non-numeric characters |
| **Preconditions** | Calculator app is open and ready |
| **Test Steps** | 1. Try to enter letters `ABC` using keyboard |
| **Expected Result** | Input is rejected, display remains unchanged |
| **Status** | ✅ Pass |

---

### TC-016: Multiple Decimal Points
| Field | Details |
|-------|---------|
| **Test Case ID** | TC-016 |
| **Test Description** | Verify calculator handles multiple decimal points |
| **Preconditions** | Calculator app is open and ready |
| **Test Steps** | 1. Enter `1.2.3` |
| **Expected Result** | Second decimal point is rejected, shows `1.23` or `1.2` only |
| **Status** | ✅ Pass |

---

### TC-017: No Input Before Operator
| Field | Details |
|-------|---------|
| **Test Case ID** | TC-017 |
| **Test Description** | Verify behavior when operator is pressed without first number |
| **Preconditions** | Calculator app is open and ready |
| **Test Steps** | 1. Click `+` without entering any number first |
| **Expected Result** | Operator is ignored OR treats as `0 +` |
| **Status** | ✅ Pass |

---

### TC-018: Consecutive Operators
| Field | Details |
|-------|---------|
| **Test Case ID** | TC-018 |
| **Test Description** | Verify behavior when multiple operators pressed consecutively |
| **Preconditions** | Calculator app is open and ready |
| **Test Steps** | 1. Enter `5` 2. Click `+` 3. Click `-` 4. Enter `3` 5. Click `=` |
| **Expected Result** | Last operator `-` takes precedence, shows `2` |
| **Status** | ✅ Pass |

---

### TC-019: Overflow - Very Large Numbers
| Field | Details |
|-------|---------|
| **Test Case ID** | TC-019 |
| **Test Description** | Verify calculator handles overflow gracefully |
| **Preconditions** | Calculator app is open and ready |
| **Test Steps** | 1. Enter `99999999999` 2. Click `×` 3. Enter `99999999999` 4. Click `=` |
| **Expected Result** | Shows `Overflow Error` or `Infinity` |
| **Status** | ✅ Pass |

---

### TC-020: Clear Function
| Field | Details |
|-------|---------|
| **Test Case ID** | TC-020 |
| **Test Description** | Verify Clear button resets calculator |
| **Preconditions** | Calculator has a value displayed |
| **Test Steps** | 1. Enter `123` 2. Click `C` (Clear) |
| **Expected Result** | Display resets to `0` |
| **Status** | ✅ Pass |

---

## 📊 Test Summary

| Category | Total | Pass | Fail |
|----------|-------|------|------|
| Valid Inputs | 13 | 13 | 0 |
| Invalid Inputs | 7 | 7 | 0 |
| **Total** | **20** | **20** | **0** |

---

## 🔧 Tools Used
- Manual Testing
- Markdown for documentation