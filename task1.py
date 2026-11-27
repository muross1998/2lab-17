class Matrix(object):
    """Базовий клас Матриця розміром m x n (варіант 9, табл. 14.1)."""

    def __init__(self, data):
        """Конструктор ініціалізації або копіювання (якщо передано інший об'єкт Matrix)."""
        if isinstance(data, Matrix):
            self._a = [list(row) for row in data._a]
        else:
            self._a = [list(row) for row in data]
        self._m = len(self._a)
        self._n = len(self._a[0]) if self._m > 0 else 0

    def copy(self):
        """Створює незалежну копію матриці."""
        return Matrix(self)

    def transpose(self):
        """Транспонування матриці m x n -> n x m (c_ji = a_ij)."""
        res = [[self._a[i][j] for i in range(self._m)] for j in range(self._n)]
        return Matrix(res)

    def __add__(self, other):
        """Перевантаження оператора + для додавання матриць m x n."""
        if not isinstance(other, Matrix) or self._m != other._m or self._n != other._n:
            raise ValueError("Розміри матриць для додавання не збігаються!")
        res = [[self._a[i][j] + other._a[i][j] for j in range(self._n)] for i in range(self._m)]
        return Matrix(res)

    def __mul__(self, other):
        """Перевантаження оператора * для множення на скаляр або на іншу матрицю."""
        if isinstance(other, (int, float)):
            res = [[self._a[i][j] * other for j in range(self._n)] for i in range(self._m)]
            return Matrix(res)
        elif isinstance(other, Matrix):
            if self._n != other._m:
                raise ValueError("Кількість стовпців 1-ї матриці != кількості рядків 2-ї!")
            r = other._n
            res = [
                [sum(self._a[i][j] * other._a[j][k] for j in range(self._n)) for k in range(r)]
                for i in range(self._m)
            ]
            return Matrix(res)
        raise TypeError("Непідтримуваний тип операнда для множення!")

    def __eq__(self, other):
        """Перевантаження оператора == для порівняння двох матриць."""
        if not isinstance(other, Matrix):
            return False
        return self._m == other._m and self._n == other._n and self._a == other._a

    def __str__(self):
        """Форматований вивід матриці."""
        return "\n".join(" ".join(f"{val:6.2f}" for val in row) for row in self._a)


class SquareMatrix3x3(Matrix):
    """Похідний клас Квадратна матриця 3x3 (успадковує Matrix)."""

    def __init__(self, data):
        super().__init__(data)
        if self._m != 3 or self._n != 3:
            raise ValueError("Матриця повинна мати розмір 3x3!")

    def determinant(self):
        """Обчислення визначника D матриці 3x3 за формулою з табл. 14.1."""
        a = self._a
        return (a[0][0] * a[1][1] * a[2][2]
                - a[0][0] * a[1][2] * a[2][1]
                - a[0][1] * a[1][0] * a[2][2]
                + a[0][1] * a[2][0] * a[1][2]
                + a[1][0] * a[0][2] * a[2][1]
                - a[0][2] * a[1][1] * a[2][0])

    def __str__(self):
        """Перевизначений метод виведення інформації (матриця + її визначник)."""
        return f"{super().__str__()}\nВизначник D = {self.determinant():.2f}"


# --- Перевірка роботи класів ---
M1 = Matrix([
    [1, 2, 3],
    [4, 5, 6]
])

M2 = Matrix([
    [6, 5, 4],
    [3, 2, 1]
])

M1_copy = M1.copy()  # копіювання об'єкта

print("Матриця M1:")
print(M1)
print("M1 == M1_copy:", M1 == M1_copy)

print("\nДодавання M1 + M2:")
print(M1 + M2)

print("\nМноження на скаляр M1 * 2.5:")
print(M1 * 2.5)

print("\nМноження матриць M1 * M2^T:")
print(M1 * M2.transpose())

S1 = SquareMatrix3x3([
    [2, 5, 7],
    [6, 3, 4],
    [5, -2, -3]
])

print("\nКвадратна матриця S1 (3x3):")
print(S1)
