# Distribo AI — Core Workflow

## 1. Workflow Overview

Distribo AI converts unstructured customer communications into validated business operations.

The processing lifecycle consists of:

1. Input reception.
2. Input normalization.
3. Customer identification.
4. Intent recognition.
5. Information extraction.
6. Product and record matching.
7. Business validation.
8. Clarification or approval.
9. Order processing or query resolution.
10. Response generation.
11. Audit and conversation history.

## 2. Stage 1 — Input Reception

The system receives customer communications through supported channels.

Initial input types:

- Plain text.
- Copied messages.
- Voice recordings.
- Transcribed audio.

Every incoming message should have a source, timestamp and associated customer or conversation reference when available.

## 3. Stage 2 — Input Normalization

Convert incoming content into a consistent representation.

For voice:

- Process the audio.
- Generate a transcription.
- Preserve the original audio reference where appropriate.
- Identify transcription uncertainty.

For text:

- Normalize unnecessary whitespace.
- Preserve meaningful product names, numbers and units.
- Identify the language or language combination.

Do not remove information that could change order meaning.

## 4. Stage 3 — Customer Identification

Identify the customer using available information such as:

- Registered phone number.
- Customer account identifier.
- Existing conversation association.
- Other verified business identifiers.

If the customer cannot be identified confidently, request clarification or human assistance.

Never associate an order with a customer based only on an uncertain name match.

## 5. Stage 4 — Intent Recognition

Classify the message into an appropriate intent.

Initial intents:

- New order.
- Order status inquiry.
- Previous order inquiry.
- Order modification.
- Order cancellation.
- Product availability inquiry.
- Payment or outstanding balance inquiry.
- Credit eligibility inquiry.
- General clarification.
- Unsupported or unknown request.

A message may contain multiple related intents.

## 6. Stage 5 — Information Extraction

Extract relevant entities.

### Order entities

- Customer reference.
- Product names.
- Product variants.
- Quantities.
- Units.
- Packaging.
- Delivery preferences.
- Special instructions.

### Payment entities

- Payment method: cash, cheque or credit.
- Payment timing.
- Credit terms, when explicitly stated.
- Other payment instructions.

### Query entities

- Order reference.
- Product reference.
- Date or time reference.
- Payment reference.
- Requested information.

AI output must follow a defined structured schema.

## 7. Stage 6 — Product and Record Matching

Match extracted information with actual business records.

Examples:

- Customer terminology → Registered product.
- Product abbreviation → Catalogue product.
- Product name → Correct size and packaging.
- Natural-language order reference → Existing order.

Matching must account for ambiguity.

If multiple products or records are plausible, do not silently select one.

## 8. Stage 7 — Business Validation

The backend performs authoritative validation.

Potential checks:

- Customer account is valid.
- Product exists and is active.
- Product variant is correct.
- Quantity and unit are valid.
- Stock availability is sufficient, if reliable stock data exists.
- Price follows configured business rules.
- Payment method is permitted.
- Credit eligibility and limits are satisfied.
- Existing order can be modified or cancelled.

AI interprets requests; backend rules determine whether operations are allowed.

## 9. Stage 8 — Clarification and Approval

The system should identify unresolved information.

Examples:

- Missing quantity.
- Ambiguous product.
- Unidentified customer.
- Conflicting payment instructions.
- Insufficient credit.
- Unavailable product.
- Unclear order reference.

Possible outcomes:

- Ask customer for clarification.
- Request human approval.
- Reject an invalid operation with an explanation.
- Continue automatically when all required checks pass and policy permits it.

## 10. Stage 9 — Order Processing

When the order satisfies all required conditions:

1. Create or update the structured order.
2. Apply the configured order status.
3. Persist relevant order items.
4. Record payment instructions separately from confirmed payment transactions.
5. Maintain an audit history.

Order modifications and cancellations must follow business authorization rules.

## 11. Stage 10 — Query Resolution

For order-related queries:

1. Identify the requested information.
2. Retrieve authorized business records.
3. Verify that the records belong to the identified customer.
4. Construct a response using retrieved facts.
5. Explain when information is unavailable.

The AI must never invent order status, delivery information or payment balances.

## 12. Stage 11 — Response Generation

Generate clear responses in an appropriate language.

Examples:

- Order received.
- Order requires clarification.
- Order is awaiting approval.
- Order status retrieved.
- Modification completed.
- Request could not be processed.

The response must accurately reflect the actual backend operation result.

## 13. Stage 12 — Audit and Conversation History

Record important events:

- Original input reference.
- Transcription, where applicable.
- Extracted intent and entities.
- Validation results.
- Clarification exchanges.
- Human approvals.
- Order operation results.
- Final response.

Store sensitive information securely and apply appropriate access and retention policies.

## 14. Core Architectural Principle

The AI engine interprets and structures communication.

The backend owns:

- Business rules.
- Data integrity.
- Authorization.
- Transactions.
- Order state.
- Approval decisions.

External automation tools may deliver or forward messages, but they must not become the authority for business operations.

## 15. Failure Handling

Every processing stage must handle failures safely.

Examples:

- Audio transcription failure.
- AI provider unavailable.
- Product matching failure.
- Database connection failure.
- Duplicate message delivery.
- Conflicting updates.
- Incomplete customer information.

A failed or uncertain operation must not silently create an incorrect order.

## 16. Development Principle

Build and test each processing stage independently before connecting the complete workflow.

Use realistic customer messages and validated distributor requirements to evaluate accuracy and reliability.
