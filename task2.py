from math import exp


class Function(object):
    """Базовий клас Function для варіанта 9 (i = 9)."""

    def __init__(self, x=0.0, i=9):
        self.x = float(x)
        self.i = int(i)

    def f(self):
        """Обчислює значення f(x) у поточній точці self.x."""
        return (self.i * self.x) / (2.5 * self.i + self.x / self.i) + (exp(self.x)) ** (self.i + 1)


class Function2(Function):
    """Похідний клас Function2 із табулюванням на проміжку [xmin, xmax]."""

    def __init__(self, x=0.0, i=9):
        super().__init__(x, i)

    def flist(self, xmin, xmax, dx):
        """Повертає список значень функції в межах [xmin, xmax] з кроком dx."""
        values = []
        curr_x = float(xmin)
        while curr_x <= xmax + 1e-9:
            self.x = 0.0 if abs(curr_x) < 1e-9 else curr_x
            values.append(self.f())
            curr_x += dx
        return values


# --- Перевірка роботи класу Function2 ---
func2 = Function2(i=9)
result_list = func2.flist(xmin=-1.0, xmax=1.0, dx=0.2)

print("Список значень функції f(x) на [-1, 1] з кроком 0.2:")
for idx, val in enumerate(result_list):
    print(f"  [{idx}] -> {val:.5f}")
