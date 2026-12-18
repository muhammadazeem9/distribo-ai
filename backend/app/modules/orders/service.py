
from uuid import UUID

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.modules.customers.models import Customer
from app.modules.products.models import Product

from app.modules.orders.schemas import (
    OrderValidationRequest,
    OrderValidationResult,
    ValidationIssue,
    ValidatedOrderItem,
)

from app.modules.orders.validators import (
    calculate_line_total,
    normalize_identifier,
)


def validate_order_request(
    db: Session,
    tenant_id: UUID,
    request: OrderValidationRequest,
) -> OrderValidationResult:

    issues: list[ValidationIssue] = []
    warnings: list[str] = []
    validated_items: list[ValidatedOrderItem] = []

    # 1. Resolve the customer within the current tenant.
    customer = db.scalar(
        select(Customer).where(
            Customer.tenant_id == tenant_id,
            Customer.customer_code == request.customer_code,
        )
    )

    if customer is None:
        issues.append(
            ValidationIssue(
                code="CUSTOMER_NOT_FOUND",
                field="customer_code",
                message="Customer was not found in this business.",
            )
        )

    elif not customer.is_active:
        issues.append(
            ValidationIssue(
                code="CUSTOMER_INACTIVE",
                field="customer_code",
                message="This customer is currently inactive.",
            )
        )

    # 2. Resolve and validate every requested product.
    for index, requested_item in enumerate(request.items):

        product = db.scalar(
            select(Product).where(
                Product.tenant_id == tenant_id,
                Product.sku == requested_item.sku,
            )
        )

        field_prefix = f"items.{index}"

        if product is None:
            issues.append(
                ValidationIssue(
                    code="PRODUCT_NOT_FOUND",
                    field=f"{field_prefix}.sku",
                    message=(
                        f"Product SKU '{requested_item.sku}' "
                        "was not found."
                    ),
                )
            )
            continue

        if not product.is_active:
            issues.append(
                ValidationIssue(
                    code="PRODUCT_INACTIVE",
                    field=f"{field_prefix}.sku",
                    message=f"Product '{product.name}' is inactive.",
                )
            )
            continue

        # We currently support exact unit matching only.
        if normalize_identifier(product.unit) != normalize_identifier(
            requested_item.unit
        ):
            issues.append(
                ValidationIssue(
                    code="UNIT_MISMATCH",
                    field=f"{field_prefix}.unit",
                    message=(
                        f"Product '{product.name}' is sold in "
                        f"'{product.unit}', not "
                        f"'{requested_item.unit}'."
                    ),
                )
            )
            continue

        line_total = calculate_line_total(
            requested_item.quantity,
            product.price,
        )

        validated_items.append(
            ValidatedOrderItem(
                product_id=product.id,
                sku=product.sku,
                product_name=product.name,
                quantity=requested_item.quantity,
                unit=product.unit,
                unit_price=product.price,
                line_total=line_total,
            )
        )

    # 3. Never return a creatable order if any validation failed.
    if issues:
        return OrderValidationResult(
            status="invalid",
            can_create_order=False,
            requires_human_approval=False,
            issues=issues,
        )

    # 4. Calculate the total using database prices.
    total_amount = sum(
        (item.line_total for item in validated_items),
        start=validated_items[0].line_total * 0,
    )

    # 5. Credit requests require a separate approval workflow.
    if request.payment_method == "credit":
        warnings.append(
            "Credit payment requires human approval. "
            "Credit availability has not yet been calculated."
        )

        return OrderValidationResult(
            status="needs_review",
            can_create_order=False,
            requires_human_approval=True,
            customer_id=customer.id,
            customer_name=customer.name,
            items=validated_items,
            total_amount=total_amount,
            warnings=warnings,
        )

    # 6. Cash, cheque, or unspecified payment can pass this
    # validation stage. No payment is recorded here.
    return OrderValidationResult(
        status="valid",
        can_create_order=True,
        requires_human_approval=False,
        customer_id=customer.id,
        customer_name=customer.name,
        items=validated_items,
        total_amount=total_amount,
        warnings=warnings,
    )
