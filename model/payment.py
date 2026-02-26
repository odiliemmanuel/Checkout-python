class Payment:
    def _init_(self, total_amount: float):
        self.__total_amount = total_amount

    def validate_payment(self, amount: float) -> bool:
        return amount >= self.__total_amount

    def calculate_balance(self, amount: float) -> float:
        return amount - self.__total_amount

    def process_payment(self, amount: float):
        if not self.validate_payment(amount):
            raise ValueError("Insufficient payment.")

        balance = self.calculate_balance(amount)

        print("\n===== RECEIPT =====")
        print(f"Total Cost:   ₦{self.__total_amount:.2f}")
        print(f"Amount Paid:  ₦{amount:.2f}")
        print(f"Balance:      ₦{balance:.2f}")
        print("===================\n")