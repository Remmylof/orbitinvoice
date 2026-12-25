# OrbitInvoice — Stellar payment requests vendors can verify

Small vendors send an invoice, the customer pays in XLM from any Stellar
wallet, and the vendor checks the payment on-chain instead of trusting a
screenshot. Built for Stellar Hacks: Full Orbit (open theme, payments).

## What it does
1. `payment_uri()` builds a SEP-7 `web+stellar:pay?...` link with the
   vendor's public address, amount, asset (XLM or issued asset) and an
   invoice memo. Any Stellar wallet can open it.
2. `invoice_id()` gives the invoice a short deterministic ID from its
   contents, so the memo and the paper invoice match.
3. `verify_payment()` checks Horizon operation records for a real payment
   to the vendor for at least the invoiced amount in the right asset.
   `fetch_operations(tx_hash)` pulls those records from Horizon testnet
   (or mainnet) with the standard library only.

No private keys anywhere. The vendor only shares a public `G...` address;
the payer signs in their own wallet; anyone can verify the tx hash.

## How to run
```bash
python3 invoice.py          # demo payment link + invoice id
python3 test_invoice.py     # PASS
```

## On Stellar
- Network: testnet (mainnet works by swapping the Horizon URL).
- Verification evidence for judges: testnet demo tx `f96390239df9612132d76e96c6f9f75d0742afb65d16fa19c31bb213a570b0ba` (memo `INV-DEMO`, 1 test XLM, ledger 6437690, Horizon testnet verified successful; payer `GCHH5SPSXTT2MR7UPFDEIJOE4PHJWO5LJYLQKG54GAETHUA2XP4NDX2S`, vendor `GCSUACJ77TUCP5UKLSTWCUO3LN6XAORIPFXZPI2S3JGJXKW444Q2S7TF`; throwaway testnet accounts, not Ridwan's wallet, no real XLM)
  See SUBMISSION.md.
- Honest status: core library + tests done during the hackathon window.
  No hosted UI yet; the SEP-7 link is the user interface for v1.

## Who it is for
Freelancers and small shops who already invoice customers and want a
payment link whose settlement they can prove, without a payment processor
taking a cut or holding funds.
