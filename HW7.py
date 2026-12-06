class Fraction:
    def __init__(self, numerator: int = 1, denominator: int = 1):
        if denominator == 0:
            raise ValueError("Знаменник не може бути рівним нулю")
        self.numerator = numerator
        self.denominator = denominator
        self.num = numerator
        self.den = denominator

    def __str__(self):
        return f"{self.numerator}/{self.denominator}"

    def __repr__(self):
        return f"Fraction({self.numerator}, {self.denominator})"


def main():
    try:
        f_a = Fraction(2, 5)
        print(f"f_a = {f_a} (чисельник: {f_a.numerator}, знаменник: {f_a.denominator})")

        f_b = Fraction(7, 9)
        print(f"f_b = {f_b} (чисельник: {f_b.num}, знаменник: {f_b.den})")

        f_def = Fraction()
        print(f"f_def = {f_def} (значення за замовчуванням)")

        f_zero = Fraction(4, 0)
    except ValueError as ex:
        print(f"Виникла помилка: {ex}")


if __name__ == '__main__':
    main()
