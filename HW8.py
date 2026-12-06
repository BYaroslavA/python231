import math


class Fraction:
    def __init__(self, numerator: int = 1, denominator: int = 1):
        if denominator == 0:
            raise ValueError("Знаменник не може дорівнювати нулю")
        self.numerator = numerator
        self.denominator = denominator
        self.num = numerator
        self.den = denominator

    def __str__(self):
        return f"{self.numerator}/{self.denominator}"

    def __repr__(self):
        return f"Fraction({self.numerator}, {self.denominator})"

    def __add__(self, other):
        if isinstance(other, Fraction):
            num_res = self.numerator * other.denominator + other.numerator * self.denominator
            den_res = self.denominator * other.denominator
        elif isinstance(other, int):
            num_res = self.numerator + other * self.denominator
            den_res = self.denominator
        elif isinstance(other, (tuple, list)):
            if len(other) != 2:
                raise TypeError("invalid content: required size of 2")
            if not (isinstance(other[0], int) and isinstance(other[1], int)):
                raise TypeError("invalid content: elements must be integer")
            if other[1] == 0:
                raise ValueError("Знаменник не може дорівнювати нулю")
            num_res = self.numerator * other[1] + other[0] * self.denominator
            den_res = self.denominator * other[1]
        elif isinstance(other, dict):
            top = other.get('numerator', other.get('num'))
            bot = other.get('denominator', other.get('den', 1))
            if top is None:
                raise TypeError("dict must contain 'numerator' key")
            if not (isinstance(top, int) and isinstance(bot, int)):
                raise TypeError("invalid content: dictionary values must be integer")
            if bot == 0:
                raise ValueError("Знаменник не може дорівнювати нулю")
            num_res = self.numerator * bot + top * self.denominator
            den_res = self.denominator * bot
        else:
            raise TypeError(f"unsupported operand type(s) for +: 'Fraction' and '{type(other).__name__}'")

        div_val = math.gcd(num_res, den_res)
        if den_res < 0:
            div_val = -div_val
        return Fraction(num_res // div_val, den_res // div_val)

    def __radd__(self, other):
        return self.__add__(other)


def main():
    frac = Fraction(1, 2)
    print(f"Початковий дріб frac = {frac}")

    print("frac + Fraction(1, 3) =", frac + Fraction(1, 3))
    print("frac + 2 =", frac + 2)
    print("3 + frac =", 3 + frac)
    print("frac + (1, 4) =", frac + (1, 4))
    print("frac + [2, 3] =", frac + [2, 3])
    print("frac + {'numerator': 1, 'denominator': 6} =", frac + {'numerator': 1, 'denominator': 6})
    print("frac + {'numerator': 2} =", frac + {'numerator': 2})

    try:
        print(frac + (1, 2, 3))
    except TypeError as ex:
        print("Помилка кортежу (розмір != 2):", ex)

    try:
        print(frac + [1, 0])
    except ValueError as ex:
        print("Помилка списку (знаменник 0):", ex)

    try:
        print(frac + {'x': 5})
    except TypeError as ex:
        print("Помилка словника (відсутній 'numerator'):", ex)

    try:
        print(frac + "1/2")
    except TypeError as ex:
        print("Помилка непідтримуваного типу:", ex)


if __name__ == '__main__':
    main()
