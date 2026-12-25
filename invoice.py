"""OrbitInvoice: Stellar payment-request + verification helpers (stdlib only).

No keys, no signing. The vendor supplies their own Stellar public address;
the payer pays from their own wallet; anyone can verify the tx on Horizon.
"""
import hashlib, json, urllib.request
from urllib.parse import quote, urlencode

HORIZON_TESTNET = "https://horizon-testnet.stellar.org"
HORIZON_MAINNET = "https://horizon.stellar.org"

def fetch_operations(tx_hash, horizon=HORIZON_TESTNET):
    """Pull operation records for a tx from Horizon (public, no keys)."""
    url = f"{horizon}/transactions/{tx_hash}/operations?limit=200"
    with urllib.request.urlopen(url, timeout=15) as r:
        return json.load(r)["_embedded"]["records"]

def verify_tx(tx_hash, destination, amount, asset_code="XLM", horizon=HORIZON_TESTNET):
    """End-to-end: does this tx hash contain the invoiced payment?"""
    return verify_payment(fetch_operations(tx_hash, horizon), destination, amount, asset_code)

def payment_uri(destination, amount, asset_code="XLM", asset_issuer=None, memo=None):
    if not destination.startswith("G") or len(destination) != 56:
        raise ValueError("destination must be a 56-char Stellar public address starting with G")
    if float(amount) <= 0:
        raise ValueError("amount must be positive")
    params = {"destination": destination, "amount": str(amount)}
    if asset_code != "XLM":
        if not asset_issuer:
            raise ValueError("asset_issuer required for non-XLM assets")
        params["asset_code"] = asset_code
        params["asset_issuer"] = asset_issuer
    if memo:
        params["memo"] = memo[:28]
        params["memo_type"] = "MEMO_TEXT"
    return "web+stellar:pay?" + urlencode(params, quote_via=quote)

def invoice_id(vendor, customer, amount, currency, items):
    blob = json.dumps([vendor, customer, str(amount), currency, items], sort_keys=True).encode()
    return hashlib.sha256(blob).hexdigest()[:16]

def verify_payment(operations, destination, amount, asset_code="XLM"):
    """operations: list of Horizon operation records for a tx. Returns matching op or None."""
    for op in operations:
        if op.get("type") != "payment":
            continue
        if op.get("to") != destination:
            continue
        if float(op.get("amount", 0)) < float(amount):
            continue
        code = "XLM" if op.get("asset_type") == "native" else op.get("asset_code")
        if code == asset_code:
            return op
    return None

if __name__ == "__main__":
    demo_dest = "G" + "A" * 55  # placeholder shape only, replace with vendor address
    print(payment_uri(demo_dest, "25", memo="INV-DEMO"))
    print("invoice_id", invoice_id("Remmy Store", "Ada", 25, "XLM", ["design work"]))
