# Distribo AI — Product Vision

## 1. Product Overview

Distribo AI is an AI-powered order processing and query resolution system designed for distribution businesses.

It understands unstructured customer communications, extracts order information, identifies payment intentions, validates requests against business records, and assists with order processing.

Customers should be able to communicate naturally instead of following rigid order formats.

## 2. The Problem We Aim to Solve

Distribution businesses receive customer communications in different formats:

- Informal text messages.
- WhatsApp messages.
- Voice notes and spoken orders.
- Urdu, English and Roman Urdu messages.
- Product abbreviations and spelling variations.
- Orders containing multiple products and quantities.
- Cash, cheque and credit-based payment requests.
- Incomplete or ambiguous order information.
- Questions about previous orders, payments and delivery status.

Manually interpreting these communications creates repetitive work and potential processing errors.

**Our problem hypothesis:** An AI-powered system can reduce manual effort by understanding these communications and converting them into validated business operations.

This hypothesis must be validated with real distributors.

## 3. Product Vision

Build an intelligent system that can:

1. Accept customer messages through supported input channels.
2. Understand text and voice-based orders.
3. Recognize customer intent.
4. Extract products, quantities, units and packaging.
5. Understand payment preferences and terms.
6. Match customer terminology with the actual product catalogue.
7. Validate requests against business records and rules.
8. Prepare structured orders for processing.
9. Answer order-related questions using actual business data.
10. Identify missing or ambiguous information and request clarification.

## 4. Core Product Capabilities

### A. Multi-Format Order Input

Support different ways customers communicate:

- Text messages.
- Copied WhatsApp conversations.
- Voice notes through speech-to-text processing.
- Mixed-language messages.
- Potential future support for images containing written orders.

### B. AI Order Understanding

Understand natural-language messages, including:

- Multiple products in one message.
- Product abbreviations and alternative names.
- Different quantity and unit formats.
- Informal language and spelling mistakes.
- Urdu, English and Roman Urdu.

### C. Product Identification

Match extracted product references with the distributor's actual catalogue.

The system must distinguish between similar products, sizes, brands and packaging.

### D. Payment Understanding

Recognize the customer's payment intention:

- Cash.
- Cheque.
- Credit-based payment.

Extract relevant payment terms when available.

For credit-based orders, check customer credit information and applicable limits when those records and policies are available.

Never assume that a customer is eligible for credit merely because they request it.

### E. Order Validation

Validate:

- Customer identity.
- Product availability.
- Product identity and packaging.
- Quantities and units.
- Pricing.
- Payment method.
- Credit eligibility, where applicable.
- Missing or inconsistent information.

### F. Order Processing Assistance

Prepare structured orders and support:

- New order creation.
- Order modifications.
- Order cancellation requests.
- Order confirmation.
- Human approval when required.

### G. Order Query Resolution

Understand and respond to questions concerning:

- Current order status.
- Previous orders.
- Product availability.
- Order quantities.
- Payment status.
- Outstanding customer balances, when supported by business records.
- Delivery information.

### H. Ambiguity and Exception Handling

The system should identify:

- Unknown products.
- Missing quantities.
- Unclear units.
- Multiple possible product matches.
- Conflicting payment instructions.
- Unrecognized customers.
- Credit-limit violations.

It should ask for clarification or escalate to a human instead of inventing information.

## 5. Initial Product Boundaries

The initial product focuses on:

- Unstructured text order understanding.
- Voice-based order understanding.
- Multi-language message interpretation.
- Product and quantity extraction.
- Cash, cheque and credit payment understanding.
- Product and customer matching.
- Order validation.
- Order processing assistance.
- Order-related query resolution.

The following remain outside the initial scope unless discovery demonstrates a genuine need:

- Complete accounting software.
- Full ERP functionality.
- HR and payroll management.
- General-purpose business chatbot.
- Unrelated workflow automation.
- Complete fleet or warehouse management systems.

## 6. AI and Human Responsibility

AI interprets customer communication and extracts information.

The custom backend enforces business rules and controls actual business operations.

AI must never invent:

- Product information.
- Product prices.
- Stock availability.
- Customer identity.
- Credit eligibility.
- Payment records.
- Order history.

Sensitive operations must follow configured authorization and approval rules.

## 7. Product Development Principle

Development will follow:

1. Real distributor problem discovery.
2. Communication and order workflow observation.
3. Requirement validation.
4. Data and architecture design.
5. Incremental implementation.
6. Testing against realistic customer messages.
7. Continuous improvement based on actual usage.

We will not implement features simply because they are technically possible.

## 8. Long-Term Vision

Make distribution order processing and order-related communication intelligent and efficient by transforming unstructured customer communications into accurate, validated and actionable business operations.
