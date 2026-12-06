from datetime import date, datetime
import requests


class NbuRate:
    def __init__(
        self,
        nbu_rate: dict | None = None,
        r030: int = 0,
        txt: str = "",
        rate: float = 0.0,
        cc: str = "",
        exchangedate: str = "",
        special: str | None = None,
    ):
        if nbu_rate is not None:
            self.r030 = nbu_rate["r030"]
            self.txt = nbu_rate["txt"]
            self.rate = nbu_rate["rate"]
            self.cc = nbu_rate["cc"]
            self.exchangedate = nbu_rate["exchangedate"]
            self.special = nbu_rate.get("special")
        else:
            self.r030 = r030
            self.txt = txt
            self.rate = rate
            self.cc = cc
            self.exchangedate = exchangedate
            self.special = special

    def __str__(self):
        return f"{self.cc} ({self.txt}): {self.rate:.4f} UAH (станом на {self.exchangedate})"


def parse_date_past(raw_text: str) -> date | None:
    raw_text = raw_text.strip()
    for date_fmt in ("%Y-%m-%d", "%d.%m.%Y"):
        try:
            return datetime.strptime(raw_text, date_fmt).date()
        except ValueError:
            continue
    return None


def main():
    now_date = date.today()
    while True:
        raw_val = input("Введіть дату з минулого (РРРР-ММ-ДД або ДД.ММ.РРРР): ")
        picked_date = parse_date_past(raw_val)
        if picked_date is None:
            print("Некоректний формат дати. Спробуйте ще раз.")
            continue
        if picked_date >= now_date:
            print(f"Дата має бути минулою (раніше {now_date}). Спробуйте ще раз.")
            continue
        break

    api_url = (
        "https://bank.gov.ua/NBUStatService/v1/statdirectory/exchange"
        f"?date={picked_date.strftime('%Y%m%d')}&json"
    )
    try:
        resp = requests.get(api_url, timeout=10)
        resp.raise_for_status()
        raw_data = resp.json()
    except requests.RequestException as ex:
        print(f"Помилка під час запиту до API НБУ: {ex}")
        return

    if not isinstance(raw_data, list) or not raw_data:
        print("Дані про курси на обрану дату відсутні.")
        return

    rates_list = [NbuRate(obj) for obj in raw_data]
    print(f"Отримано {len(rates_list)} курсів на {picked_date.strftime('%d.%m.%Y')}.")

    search_q = input("Введіть назву валюти або її код (наприклад, USD або долар): ").strip().lower()
    if not search_q:
        print("Запит для пошуку порожній.")
        return

    matched = [
        item for item in rates_list
        if search_q in item.txt.lower() or search_q in item.cc.lower()
    ]

    if matched:
        for item in matched:
            print(item)
    else:
        print(f"Валюту за запитом '{search_q}' не знайдено.")


if __name__ == "__main__":
    main()
