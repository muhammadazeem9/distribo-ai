# Distribo AI — Order Input Examples

## 1. Standard Text Order

**Input:**

"Send 10 cartons of Pepsi 1.5L and 5 cartons of 7Up 1.5L."

**Expected understanding:**

- Intent: New order
- Product 1: Pepsi 1.5L
- Quantity: 10 cartons
- Product 2: 7Up 1.5L
- Quantity: 5 cartons
- Payment method: Not specified
- Status: Requires payment-term handling according to business policy.

## 2. Informal Roman Urdu Order

**Input:**

"Kal 5 carton Pepsi aur 3 carton sting bhej dena."

**Expected understanding:**

- Intent: New order
- Delivery preference: Tomorrow
- Product 1: Pepsi
- Quantity: 5 cartons
- Product 2: Sting
- Quantity: 3 cartons
- Language: Roman Urdu
- Status: Product variant confirmation if needed.

## 3. Mixed-Language Order

**Input:**

"Bhai 10 carton Pepsi 1.5 liter aur 2 carton mineral water bhej dena."

**Expected understanding:**

- Intent: New order
- Product 1: Pepsi 1.5L
- Quantity: 10 cartons
- Product 2: Mineral water
- Quantity: 2 cartons
- Language: Mixed Urdu and English.

## 4. Voice-Based Order

**Input:**

A customer sends a voice note:

"Assalam o alaikum, mujhe kal das carton Pepsi aur paanch carton 7Up chahiye."

**Expected understanding:**

- Input type: Audio
- Speech-to-text transcription required.
- Intent: New order
- Product 1: Pepsi
- Quantity: 10 cartons
- Product 2: 7Up
- Quantity: 5 cartons
- Delivery preference: Tomorrow.

## 5. Cash Payment Order

**Input:**

"Send 8 cartons of Pepsi. Payment cash on delivery."

**Expected understanding:**

- Intent: New order
- Product: Pepsi
- Quantity: 8 cartons
- Payment method: Cash
- Payment timing: On delivery.

## 6. Cheque Payment Order

**Input:**

"Send 12 cartons of Pepsi. I will pay by cheque."

**Expected understanding:**

- Intent: New order
- Product: Pepsi
- Quantity: 12 cartons
- Payment method: Cheque
- Cheque details: Not provided.
- Status: Apply distributor cheque policy.

## 7. Credit-Based Order

**Input:**

"Send 20 cartons of Pepsi on my usual credit."

**Expected understanding:**

- Intent: New order
- Product: Pepsi
- Quantity: 20 cartons
- Payment method: Credit
- Credit terms: Refer to customer account.
- Status: Requires credit eligibility validation.

## 8. Order Status Query

**Input:**

"Bhai mera kal wala order deliver hua ya nahi?"

**Expected understanding:**

- Intent: Order status query
- Reference: Previous day's order
- Required action: Identify customer and retrieve matching order.
- If multiple orders match: Ask for clarification.

## 9. Previous Order Modification

**Input:**

"Kal wale order mein Pepsi 10 ki jagah 15 carton kar do."

**Expected understanding:**

- Intent: Modify existing order
- Product: Pepsi
- Previous quantity: 10 cartons
- Requested quantity: 15 cartons
- Required action: Identify the correct order and check whether modification is allowed.

## 10. Missing Quantity

**Input:**

"Send Pepsi and 7Up tomorrow."

**Expected understanding:**

- Intent: New order
- Products: Pepsi and 7Up
- Quantities: Missing
- Status: Requires clarification.
- The system must not invent quantities.

## 11. Ambiguous Product

**Input:**

"Send 5 cartons of Pepsi."

**Business catalogue contains:**

- Pepsi 250ml
- Pepsi 500ml
- Pepsi 1L
- Pepsi 1.5L

**Expected understanding:**

- Intent: New order
- Product: Pepsi
- Quantity: 5 cartons
- Product variant: Ambiguous
- Status: Ask customer to select the required variant.

## 12. Payment and Order Query

**Input:**

"How much is my pending balance, and can I place another order on credit?"

**Expected understanding:**

- Intent: Multiple related queries
- Query 1: Outstanding customer balance
- Query 2: Credit eligibility for a new order
- Required action: Retrieve account balance and validate credit policy.
- The system must not assume credit approval.

## 13. Unclear Voice Transcription

**Input:**

A voice note is transcribed as:

"Send ten cartons of Pepsi and ... cartons of Sting."

**Expected understanding:**

- Intent: New order
- Pepsi quantity: 10 cartons
- Sting quantity: Unclear
- Status: Ask for clarification about Sting quantity.

## 14. Important Testing Principle

Every example must be evaluated against:

1. Correct intent recognition.
2. Accurate product extraction.
3. Accurate quantity and unit extraction.
4. Correct payment interpretation.
5. Customer and order identification.
6. Proper ambiguity detection.
7. No invented business information.
8. Appropriate clarification or approval behavior.

These examples are initial test scenarios, not confirmed distributor requirements.
