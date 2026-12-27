
class BankAccount:

    # سازنده کلاس
    def __init__(self, owner, balance, is_active=True):
        self.owner = owner
        self.is_active = is_active

        if balance < 0:
            raise ValueError("موجودی نمی‌تواند منفی باشد")

        self._balance = balance
        self._history = []

    # فاز اول: مدیریت موجودی با Property
    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self, value):
        if not self.is_active:
            raise ValueError("حساب مسدود است")

        if value < 0:
            raise ValueError("موجودی نمی‌تواند منفی باشد")

        self._balance = value

    # واریز وجه
    def deposit(self, amount):
        if not self.is_active:
            raise ValueError("حساب مسدود است")

        if amount <= 0:
            raise ValueError("مبلغ واریزی باید مثبت باشد")

        self.balance = self.balance + amount
        self._history.append(f"Deposit: {amount}")

    # برداشت وجه
    def withdraw(self, amount):
        if not self.is_active:
            raise ValueError("حساب مسدود است")

        if amount <= 0:
            raise ValueError("مبلغ برداشت باید مثبت باشد")

        if amount > self.balance:
            raise ValueError("موجودی کافی نیست")

        self.balance = self.balance - amount
        self._history.append(f"Withdraw: {amount}")

    # فاز دوم: تاریخچه تراکنش‌ها
    @property
    def history(self):
        return self._history.copy()

    def __len__(self):
        return len(self._history)

    def __getitem__(self, index):
        return self._history[index]

    # فاز سوم: متدهای جادویی
    def __str__(self):
        return f"Account {self.owner} | Balance: {self.balance} Toman"
    def __repr__(self):
        return f"BankAccount({self.owner!r}, {self.balance!r})"

    def __eq__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented
        return self.balance == other.balance

    def __lt__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented
        return self.balance < other.balance

    def __add__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented

        return BankAccount(
            f"{self.owner} & {other.owner}",
            self.balance + other.balance
        )

    def __iadd__(self, amount):
        self.deposit(amount)
        return self

    # فاز چهارم: مدیریت وضعیت حساب
    def close_account(self):
        self.is_active = False

    def __float__(self):
        return float(self.balance)

    def __bool__(self):
        return self.is_active and self.balance > 0
