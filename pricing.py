CURRENCY = "USD"


TAX_RATE = 0.08
DISCOUNT_RATE = 0.15

def calculate_total(subtotal: float) -> dict:
    discount_amount = round(subtotal * DISCOUNT_RATE, 2)
    taxable = subtotal - discount_amount
    tax_amount = round(taxable * TAX_RATE, 2)
    total = round(taxable + tax_amount, 2)
    return {
        "currency": CURRENCY,
        "subtotal": subtotal,
        "discount": discount_amount,
        "tax": tax_amount,
        "total": total,
    }
