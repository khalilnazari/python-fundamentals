from interfaces.payment import PaymentMethod, PaymentResult


class PaymentService:
    def __init__(self):
        self._transactions: dict[str, PaymentResult] = {}

    def process_payment(
        self,
        payment_method: PaymentMethod,
        amount: float,
    ) -> PaymentResult:
        if amount <= 0:
            raise ValueError("Amount must be greater than zero")

        result = payment_method.pay(amount)

        if result.success:
            self._transactions[result.transaction_id] = result

        return result

    def refund_payment(
        self,
        payment_method: PaymentMethod,
        transaction_id: str,
        amount: float,
    ) -> PaymentResult:
        if transaction_id not in self._transactions:
            raise ValueError("Transaction not found")

        if amount <= 0:
            raise ValueError("Refund amount must be greater than zero")

        original = self._transactions[transaction_id]

        if amount > original.amount:
            raise ValueError("Refund exceeds original payment amount")

        return payment_method.refund(transaction_id, amount)

    def get_transaction(self, transaction_id: str) -> PaymentResult | None:
        return self._transactions.get(transaction_id)
