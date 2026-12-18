
from decimal import Decimal

from sqlalchemy import select

from app.db.session import SessionLocal
from app.modules.tenants.models import Tenant
from app.modules.customers.models import Customer
from app.modules.products.models import Product


TENANT_DATA = {
    "name": "Demo Beverage Distribution",
    "slug": "demo-beverage-distribution",
}

CUSTOMERS = [
    {
        "customer_code": "CUS-001",
        "name": "Al Madina General Store",
        "phone": "+923001112233",
        "email": "madina@example.com",
        "address": "Johar Town, Lahore",
        "credit_limit": Decimal("100000.00"),
    },
    {
        "customer_code": "CUS-002",
        "name": "City Mart",
        "phone": "+923002223344",
        "email": "citymart@example.com",
        "address": "Model Town, Lahore",
        "credit_limit": Decimal("50000.00"),
    },
    {
        "customer_code": "CUS-003",
        "name": "Hassan Traders",
        "phone": "+923003334455",
        "email": "hassan@example.com",
        "address": "Shahdara, Lahore",
        "credit_limit": Decimal("0.00"),
    },
]

PRODUCTS = [
    {
        "sku": "BEV-001",
        "name": "Pepsi 1.5L",
        "description": "Pepsi 1.5 litre bottle",
        "unit": "carton",
        "price": Decimal("2100.00"),
    },
    {
        "sku": "BEV-002",
        "name": "Coca-Cola 1.5L",
        "description": "Coca-Cola 1.5 litre bottle",
        "unit": "carton",
        "price": Decimal("2150.00"),
    },
    {
        "sku": "BEV-003",
        "name": "Sprite 1.5L",
        "description": "Sprite 1.5 litre bottle",
        "unit": "carton",
        "price": Decimal("2050.00"),
    },
    {
        "sku": "BEV-004",
        "name": "Pepsi 500ml",
        "description": "Pepsi 500ml bottle",
        "unit": "carton",
        "price": Decimal("1800.00"),
    },
    {
        "sku": "BEV-005",
        "name": "Mineral Water 1.5L",
        "description": "Bottled mineral water 1.5 litre",
        "unit": "carton",
        "price": Decimal("900.00"),
    },
]


def get_or_create_tenant(db):
    tenant = db.scalar(
        select(Tenant).where(Tenant.slug == TENANT_DATA["slug"])
    )

    if tenant:
        return tenant, False

    tenant = Tenant(**TENANT_DATA)
    db.add(tenant)
    db.flush()

    return tenant, True


def seed_customers(db, tenant_id):
    created = 0
    existing = 0

    for data in CUSTOMERS:
        customer = db.scalar(
            select(Customer).where(
                Customer.tenant_id == tenant_id,
                Customer.customer_code == data["customer_code"],
            )
        )

        if customer:
            existing += 1
            continue

        db.add(Customer(tenant_id=tenant_id, **data))
        created += 1

    return created, existing


def seed_products(db, tenant_id):
    created = 0
    existing = 0

    for data in PRODUCTS:
        product = db.scalar(
            select(Product).where(
                Product.tenant_id == tenant_id,
                Product.sku == data["sku"],
            )
        )

        if product:
            existing += 1
            continue

        db.add(Product(tenant_id=tenant_id, **data))
        created += 1

    return created, existing


def seed_demo_data():
    with SessionLocal() as db:
        with db.begin():
            tenant, tenant_created = get_or_create_tenant(db)

            customer_created, customer_existing = seed_customers(
                db, tenant.id
            )

            product_created, product_existing = seed_products(
                db, tenant.id
            )

            print("\nDistribo AI - Demo Seed Results")
            print("--------------------------------")
            print(
                f"Tenant: {tenant.name} "
                f"({'created' if tenant_created else 'already exists'})"
            )
            print(f"Customers created: {customer_created}")
            print(f"Customers already existing: {customer_existing}")
            print(f"Products created: {product_created}")
            print(f"Products already existing: {product_existing}")
            print(f"Tenant ID: {tenant.id}")


if __name__ == "__main__":
    seed_demo_data()
