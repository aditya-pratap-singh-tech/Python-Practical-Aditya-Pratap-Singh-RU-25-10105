# Name: Aditya Pratap Singh
# Roll Number: RU-25-10105
# Unit: Unit 2
# Question Number: 2.1 (Helper Module)

"""Helper utilities for inventory management, set analytics, and billing."""

import datetime
import math


def add_item_to_cart(
    inventory: dict[str, dict[str, object]],
    cart: list[dict[str, object]],
    code: str,
    quantity: int,
) -> tuple[bool, str]:
    """Validate stock and add or merge a line item into the shopping cart."""
    normalized_code = code.strip().upper()
    if normalized_code not in inventory:
        return False, f"Product code '{normalized_code}' not found in inventory."
    if quantity <= 0:
        return False, "Quantity must be a positive integer."

    product = inventory[normalized_code]
    available_stock = int(product["stock"])
    if quantity > available_stock:
        return False, f"Insufficient stock for {product['name']} (available: {available_stock})."

    product["stock"] = available_stock - quantity
    unit_price = float(product["price"])

    for entry in cart:
        if entry["code"] == normalized_code:
            entry["quantity"] = int(entry["quantity"]) + quantity
            entry["line_total"] = round(float(entry["quantity"]) * unit_price, 2)
            return True, f"Updated '{product['name']}' quantity in cart to {entry['quantity']}."

    cart.append(
        {
            "code": normalized_code,
            "name": str(product["name"]),
            "category": str(product["category"]),
            "unit_price": unit_price,
            "quantity": quantity,
            "line_total": round(unit_price * quantity, 2),
        }
    )
    return True, f"Added {quantity} x {product['name']} to cart."


def analyze_cart_promotions(
    cart: list[dict[str, object]],
    promo_categories: set[str],
    promo_codes: set[str],
) -> dict[str, set[str]]:
    """Use set operations to compare purchased categories and items against promotions."""
    purchased_categories = {str(item["category"]) for item in cart}
    purchased_codes = {str(item["code"]) for item in cart}

    return {
        "purchased_categories": purchased_categories,
        "matched_promo_categories": purchased_categories & promo_categories,
        "unclaimed_promo_categories": promo_categories - purchased_categories,
        "all_tracked_categories": purchased_categories | promo_categories,
        "matched_promo_items": purchased_codes & promo_codes,
        "non_promo_items": purchased_codes - promo_codes,
    }


def determine_discount_rate(subtotal: float) -> float:
    """Return tiered discount rate based on order subtotal."""
    if subtotal >= 5000.0:
        return 0.15
    if subtotal >= 2000.0:
        return 0.10
    if subtotal >= 1000.0:
        return 0.05
    return 0.0


def compute_bill_summary(
    cart: list[dict[str, object]],
    gst_rate: float = 0.18,
) -> dict[str, float]:
    """Calculate subtotal, tiered discount, GST, and rounded final payable total."""
    subtotal = math.fsum(float(item["line_total"]) for item in cart)
    discount_rate = determine_discount_rate(subtotal)
    discount_amount = round(subtotal * discount_rate, 2)
    taxable_amount = round(subtotal - discount_amount, 2)
    gst_amount = round(taxable_amount * gst_rate, 2)
    net_total = round(taxable_amount + gst_amount, 2)
    rounded_payable = float(math.ceil(net_total))

    return {
        "subtotal": round(subtotal, 2),
        "discount_rate_pct": round(discount_rate * 100, 1),
        "discount_amount": discount_amount,
        "taxable_amount": taxable_amount,
        "gst_rate_pct": round(gst_rate * 100, 1),
        "gst_amount": gst_amount,
        "net_total": net_total,
        "rounded_payable": rounded_payable,
    }


def format_invoice(
    cart: list[dict[str, object]],
    summary: dict[str, float],
    set_report: dict[str, set[str]],
) -> str:
    """Build a formatted, timestamped retail invoice."""
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    lines = [
        "=" * 64,
        "                 RETAIL STORE TAX INVOICE",
        f"Generated At: {timestamp}",
        "=" * 64,
        f"{'Code':<8}{'Item':<22}{'Qty':>5}{'Price':>12}{'Total':>14}",
        "-" * 64,
    ]
    for item in cart:
        lines.append(
            f"{item['code']:<8}{str(item['name'])[:21]:<22}"
            f"{int(item['quantity']):>5}{float(item['unit_price']):>12.2f}"
            f"{float(item['line_total']):>14.2f}"
        )

    lines.extend(
        [
            "-" * 64,
            f"{'Subtotal:':<47}{summary['subtotal']:>14.2f}",
            f"{'Tiered Discount (' + str(summary['discount_rate_pct']) + '%):':<47}-{summary['discount_amount']:>13.2f}",
            f"{'Taxable Amount:':<47}{summary['taxable_amount']:>14.2f}",
            f"{'GST (' + str(summary['gst_rate_pct']) + '%):':<47}+{summary['gst_amount']:>13.2f}",
            f"{'Net Total:':<47}{summary['net_total']:>14.2f}",
            f"{'Payable (math.ceil):':<47}{summary['rounded_payable']:>14.2f}",
            "-" * 64,
            f"Purchased Categories : {sorted(set_report['purchased_categories'])}",
            f"Promo Categories Hit : {sorted(set_report['matched_promo_categories'])}",
            f"Promo Items Bought   : {sorted(set_report['matched_promo_items'])}",
            "=" * 64,
        ]
    )
    return "\n".join(lines)
