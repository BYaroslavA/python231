def process_args(*args, **kwargs) -> None:
    if "name" in kwargs:
        print(f"Привіт, {kwargs['name']}")

    total_sum = 0
    for val in args:
        if isinstance(val, (int, float)) and not isinstance(val, bool):
            total_sum += val

    print(f"Сума числових значень: {total_sum}")


def main():
    process_args(8, "перевірка", 12.5, False, 4, name="Максим")
    process_args(2, 4, 6, [3, 5], None, 1.5, age=21, city="Харків")
    process_args(name="Ольга")


if __name__ == '__main__':
    main()
