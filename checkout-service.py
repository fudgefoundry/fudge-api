
from decimal import Decimal

from product_service import get_products


def validate_basket(items):
    if not items:
        raise ValueError("Your basket is empty.")

    products = get_products()

    # Build a lookup of variants using the product API response.
    variants = {}

    for product in products:
        for variant in product.get("variants", []):
            variants[variant["id"]] = (product, variant)

    validated_items = []
    seen_variants = set()
    basket_total = Decimal("0.00")
    currency = None

    for item in items:
        variant_id = item.get("variant_id")
        quantity = item.get("quantity")

        if not isinstance(variant_id, str) or not variant_id:
            raise ValueError("Invalid product variant.")

        if type(quantity) is not int or quantity <= 0:
            raise ValueError("Quantity must be a positive whole number.")

        if variant_id in seen_variants:
            raise ValueError("Duplicate product variants are not allowed.")

        seen_variants.add(variant_id)

        if variant_id not in variants:
            raise ValueError(f"Product variant not found: {variant_id}")

        product, variant = variants[variant_id]

        stock = variant.get("stock")

        if type(stock) is not int or stock < 0:
            raise RuntimeError(
                f"Invalid stock information for variant: {variant_id}"
            )

        if quantity > stock:
            raise ValueError(
                f"Not enough stock available for {product['name']}."
            )

        if currency is None:
            currency = product["currency"]
        elif currency != product["currency"]:
            raise RuntimeError("Products have inconsistent currencies.")

        unit_price = Decimal(str(variant["price"]))
        line_total = unit_price * quantity

        validated_items.append({
            "product_id": product["id"],
            "product_name": product["name"],
            "variant_id": variant_id,
            "sku": variant["sku"],
            "weight": variant["weight"],
            "quantity": quantity,
            "unit_price": float(unit_price),
            "line_total": float(line_total)
        })

        basket_total += line_total

    return {
        "items": validated_items,
        "currency": currency,
        "total": float(basket_total)
    }
