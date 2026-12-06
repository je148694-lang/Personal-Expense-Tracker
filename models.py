
class Transaction:
    def __init__(self, transaction_id, amount, category, date, description):
        self.transaction_id = transaction_id
        self.__amount = amount  # Private attribute
        self.category = category
        self.date = date
        self.description = description

    # Getter for private amount
    @property
    def amount(self):
        return self.__amount

    # Setter for private amount
    @amount.setter
    def amount(self, value):
        if value <= 0:
            raise ValueError("Amount must be greater than zero.")
        self.__amount = value

    def get_details(self):
        return f"{self.date} | {self.category} | Rs.{self.amount:.2f}"


class Expense(Transaction):
    def __init__(self, transaction_id, amount, category, date, description):
        super().__init__(transaction_id, amount, category, date, description)
        self.__type = "Expense"

    def get_details(self):
        return f"[EXPENSE] {super().get_details()}"


class Income(Transaction):
    def __init__(self, transaction_id, amount, category, date, description):
        super().__init__(transaction_id, amount, category, date, description)
        self.__type = "Income"

    def get_details(self):
        return f"[INCOME] {super().get_details()}"
