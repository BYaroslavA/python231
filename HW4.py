exc_dict = {
    "1": TypeError,
    "2": ValueError,
    "3": OSError,
    "4": IndexError,
    "5": KeyError,
    "6": ZeroDivisionError,
}


def run_exception(exc_cls):
    try:
        raise exc_cls
    except TypeError:
        print("Оброблено виняток TypeError")
    except ValueError:
        print("Оброблено виняток ValueError")
    except OSError:
        print("Оброблено виняток OSError")
    except IndexError:
        print("Оброблено виняток IndexError")
    except KeyError:
        print("Оброблено виняток KeyError")
    except ZeroDivisionError:
        print("Оброблено виняток ZeroDivisionError")


def main():
    while True:
        print("\nОберіть тип винятку:")
        for num, exc in exc_dict.items():
            print(f"{num}. {exc.__name__}")
        print("0. Вихід")

        opt = input("> ").strip()

        if opt == "0":
            break
        elif opt in exc_dict:
            run_exception(exc_dict[opt])
        else:
            print("Помилковий вибір, спробуйте ще раз")


if __name__ == '__main__':
    main()
