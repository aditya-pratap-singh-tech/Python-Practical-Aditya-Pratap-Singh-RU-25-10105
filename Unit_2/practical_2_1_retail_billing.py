# Name: Aditya Pratap Singh
# Roll Number: RU-25-10105
# Unit: Unit 2
# Question Number: 2.1

"""Modular Retail Inventory & Billing System."""

import datetime
import math
import billing_utils


def create_initial_inventory() -> dict[str, dict[str, object]]:
    """Return nested dictionary representing store inventory."""
    return {
        "P101": {"name": "Wireless Mouse", "category": "Electronics", "price": 799.0, "stock": 15},
        "P102": {"name": "Mechanical Keyboard", "category": "Electronics", "price": 2499.0, "stock": 8},
        "P201": {"name": "Python Notebook", "category": "Stationery", "price": 180.0, "stock": 40},
        "P202": {"name": "Gel Pen Pack", "category": "Stationery", "price": 120.0, "stock": 30},
        "P301": {"name": "Laptop Sleeve", "category": "Accessories", "price": 950.0, "stock": 12},
        "P401": {"name": "Insulated Bottle", "category": "Lifestyle", "price": 650.0, "stock": 20},
    }


def display_inventory(inventory: dict[str, dict[str, object]]) -> None:
    """Print store inventory in tabular format."""
    print("\n--- Current Store Inventory ---")
    print(f"{'Code':<8}{'Product Name':<22}{'Category':<15}{'Price (INR)':>12}{'Stock':>8}")
    print("-" * 65)
    for code, details in inventory.items():
        print(
            f"{code:<8}{str(details['name']):<22}{str(details['category']):<15}"
            f"{float(details['price']):>12.2f}{int(details['stock']):>8}"
        )


def display_set_analytics(
    cart: list[dict[str, object]],
    promo_categories: set[str],
    promo_codes: set[str],
) -> None:
    """Print cart contents and set-operation insights against promotional sets."""
    if not cart:
        print("\nCart is currently empty.")
        return

    print("\n--- Current Shopping Cart ---")
    for idx, item in enumerate(cart, start=1):
        print(
            f"{idx}. {item['code']} - {item['name']} ({item['category']}) | "
            f"Qty: {item['quantity']} x {item['unit_price']:.2f} = {item['line_total']:.2f}"
        )

    analytics = billing_utils.analyze_cart_promotions(cart, promo_categories, promo_codes)
    print("\n--- Promotional Set Operations ---")
    print(f"Unique Purchased Categories : {analytics['purchased_categories']}")
    print(f"Matched Promo Categories    : {analytics['matched_promo_categories']}")
    print(f"Unclaimed Promo Categories  : {analytics['unclaimed_promo_categories']}")
    print(f"Union of Categories         : {analytics['all_tracked_categories']}")
    print(f"Matched Promo Item Codes    : {analytics['matched_promo_items']}")


def main() -> None:
    """Run the interactive retail inventory and billing application."""
    inventory = create_initial_inventory()
    cart: list[dict[str, object]] = []
    promo_categories = {"Electronics", "Accessories"}
    promo_codes = {"P102", "P202", "P301"}

    session_start = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"=== Modular Retail Inventory & Billing System (Session: {session_start}) ===")

    while True:
        print("\n1. View Inventory")
        print("2. Add Item to Cart")
        print("3. View Cart & Promotional Set Analytics")
        print("4. Generate Timestamped Invoice & Checkout")
        print("5. Exit")

        try:
            choice = input("Select an option (1-5): ").strip()
        except EOFError:
            break

        if choice == "1":
            display_inventory(inventory)
        elif choice == "2":
            display_inventory(inventory)
            code = input("Enter product code: ").strip()
            try:
                qty = int(input("Enter quantity: ").strip())
            except ValueError:
                print("Invalid quantity: please enter an integer.")
                continue
            success, message = billing_utils.add_item_to_cart(inventory, cart, code, qty)
            print(message)
            if success:
                subtotal = math.fsum(float(entry["line_total"]) for entry in cart)
                print(f"Running Cart Subtotal: INR {subtotal:.2f}")
        elif choice == "3":
            display_set_analytics(cart, promo_categories, promo_codes)
        elif choice == "4":
            if not cart:
                print("Cannot checkout an empty cart.")
                continue
            summary = billing_utils.compute_bill_summary(cart, gst_rate=0.18)
            set_report = billing_utils.analyze_cart_promotions(cart, promo_categories, promo_codes)
            invoice = billing_utils.format_invoice(cart, summary, set_report)
            print("\n" + invoice)
            cart.clear()
            print("Checkout completed and cart cleared.")
        elif choice == "5":
            print("Exiting Retail Billing System. Goodbye!")
            break
        else:
            print("Invalid option. Please choose between 1 and 5.")


if __name__ == "__main__":
    main()
