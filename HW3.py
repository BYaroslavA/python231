import math

avg_a = lambda nums: sum(nums) / len(nums)
avg_g = lambda nums: math.prod(nums) ** (1 / len(nums))
avg_h = lambda nums: len(nums) / sum(1 / el for el in nums)


def best_strategy(methods, items):
    if isinstance(items, (tuple, list)) and len(items) > 0 and callable(items[0]):
        methods, items = items, methods

    best_idx = 0
    best_val = methods[0](items)

    for idx in range(1, len(methods)):
        cur_val = methods[idx](items)
        if cur_val < best_val:
            best_val = cur_val
            best_idx = idx

    return best_idx, best_val


def main():
    items = (1, 2, 3, 4, 5, 6, 7, 8)
    methods = (avg_a, avg_g, avg_h)

    res = best_strategy(methods, items)
    print("Індекс найкращої стратегії:", res[0])
    print("Мінімальне значення:", res[1])
    print("Результат у вигляді кортежу:", res)


if __name__ == '__main__':
    main()
