#!C:/Users/bortn/AppData/Local/Python/bin/python.exe
import os


def main():
    print("Content-Type: text/plain; charset=utf-8")
    print()

    for env_key, env_val in os.environ.items():
        if env_key.startswith("HTTP_"):
            raw_name = env_key[5:]
            header_name = "-".join(part.capitalize() for part in raw_name.split("_"))
            print(f"{header_name}: {env_val}")


if __name__ == "__main__":
    main()
