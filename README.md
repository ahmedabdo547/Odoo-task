## Assumptions Made
1. **Quantity Handling:** If a customer purchases a quantity > 1 of a pack, the total hours added equals (Pack Hours * Quantity).
2. **Computed Field Requirement:** To strictly adhere to the requirement that `remaining_support_hours` must be a computed field based on transaction history, a new model `service.wallet.transaction` was created to act as a ledger.
3. **Cancellation Edge Cases:** Hours are added upon SO Confirmation. If the SO is later cancelled, manual reconciliation is required to prevent negative balance states.
