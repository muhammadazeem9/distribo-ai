# Validation Rules — Distribo AI

**Status:** Draft — Product Discovery  
**Purpose:** Define how AI-extracted information is validated before an order or query is processed.

## 1. Core Validation Principles

These are fundamental system principles:

1. AI must never invent customer details, products, quantities, prices, stock, payment status, credit limits, or order status.
2. The backend and connected business records are the source of truth.
3. AI interprets customer communication; backend logic validates and authorizes actions.
4. Ambiguous product or customer matches must trigger clarification rather than silent selection.
5. Missing required information must be requested before processing.
6. Every important decision and action must be traceable.
7. A request for credit is not credit approval.
8. Payment instructions are not proof of payment.
9. Users must only access data they are authorized to view.
10. Uncertain or sensitive actions must follow an appropriate approval process.

## 2. Customer Validation

Before processing an order:

- Identify the customer using an authorized identifier or verified account context.
- Check whether the customer account exists.
- Check whether the account is active.
- Detect multiple possible customer matches.
- Never assume identity based only on an unverified name.

**Unresolved questions:**

- How do distributors identify customers today?
- Do they use phone numbers, customer codes, business names, or WhatsApp numbers?
- Can one customer have multiple delivery locations?

## 3. Product Validation

For every requested product:

- Match the extracted product against the actual product catalog.
- Validate product identity and available variants.
- Validate packaging and unit of measurement.
- Check whether the requested quantity is valid.
- Retrieve the authoritative price from business records.
- Check stock availability only if a reliable stock source is connected.

If multiple products match, ask the customer to clarify.

**Unresolved questions:**

- Do distributors use different names for the same product?
- Are products ordered by cartons, boxes, pieces, kilograms, or other units?
- Are product substitutions allowed?
- Can customers order products that are currently out of stock?

## 4. Quantity and Order Validation

- Quantity must be present before an order can be finalized.
- Quantity must follow the product's accepted unit.
- Invalid or contradictory quantities must trigger clarification.
- Backend calculations must determine totals.
- AI-generated calculations must never override backend calculations.
- Repeated messages should be checked for possible duplicate orders.

A suspected duplicate should be flagged or reviewed, not automatically rejected without context.

## 5. Payment Validation

Distribo AI must distinguish between:

| Payment method | What the system should understand            |
| -------------- | -------------------------------------------- |
| Cash           | Customer intends to pay in cash              |
| Cheque         | Customer intends to pay by cheque            |
| Credit         | Customer requests payment under credit terms |

Important rules:

- A payment method must not automatically mark an order as paid.
- Payment confirmation requires verified business records or an authorized confirmation.
- Cheque received and cheque cleared are different events.
- Payment instructions must be stored separately from confirmed payment transactions.

## 6. Credit Validation

For credit-based orders, the system may need to check:

- Customer credit eligibility.
- Assigned credit limit.
- Existing outstanding balance.
- Existing unpaid invoices.
- Available credit.
- Distributor-specific credit policy.

**Important:** The AI may identify a credit request and collect the necessary information, but it cannot approve credit by itself.

**Business rules requiring discovery:**

- Does the distributor maintain customer credit limits?
- Does an overdue balance block new orders?
- Can an order exceed the available credit with manager approval?
- Are credit terms different for different customers?

## 7. Voice and Language Validation

For voice messages:

- Preserve the original audio reference according to the agreed retention policy.
- Transcribe before extracting order details.
- Track transcription confidence where available.
- Verify uncertain product names, quantities, and payment instructions.
- Ask for clarification when transcription is unclear.

Supported language scenarios should include:

- Urdu
- English
- Roman Urdu
- Mixed Urdu and English

The original message must remain available for traceability. Language normalization must not silently change product names, numbers, or quantities.

## 8. Order and Query Validation

The system should distinguish between:

- New order
- Order status inquiry
- Previous order inquiry
- Order modification
- Order cancellation
- Product availability inquiry
- Payment or balance inquiry
- Credit eligibility inquiry
- Clarification request
- Unknown or unsupported request

For queries, responses must come from authorized business records. If the required information is unavailable, the system must say so rather than guess.

Modifications and cancellations must verify the referenced order and the user's authorization.

## 9. Approval and Exception Handling

Human review may be required when:

- Customer identity is uncertain.
- Product matching is ambiguous.
- Credit policy requires approval.
- A request conflicts with business rules.
- An order modification or cancellation is sensitive.
- Voice transcription is unreliable.
- A requested action cannot be safely completed.

The system should record:

- Original customer input.
- Extracted information.
- Validation results.
- Reason for clarification or rejection.
- Approval decision, if applicable.
- Final action and response.

## 10. Business Rules Still Requiring Market Validation

The following must not be treated as confirmed requirements until actual distributors are interviewed:

1. Credit limit and overdue-balance policies.
2. Product substitution rules.
3. Stock reservation and partial fulfillment.
4. Duplicate order detection behavior.
5. Order modification and cancellation windows.
6. Customer identification methods.
7. Accepted packaging and unit conversions.
8. Cheque acceptance and clearance workflow.
9. Human approval responsibilities.
10. Voice message retention requirements.

## 11. Core Safety Rule

**AI interprets. Backend validates. Authorized users approve when necessary. Business records determine the truth.**

Distribo AI must never convert an uncertain interpretation into a confirmed business transaction.
