from invoice import payment_uri, invoice_id, verify_payment
dest = "G" + "B" * 55
uri = payment_uri(dest, "10.5", memo="INV-1")
assert uri.startswith("web+stellar:pay?") and "amount=10.5" in uri
assert invoice_id("v", "c", 10, "XLM", ["x"]) == invoice_id("v", "c", 10, "XLM", ["x"])
ops = [{"type": "payment", "to": dest, "amount": "10.5000000", "asset_type": "native"}]
assert verify_payment(ops, dest, "10.5") is not None
assert verify_payment(ops, dest, "11") is None
print("PASS")
