from datetime import date, datetime
import mysql.connector


db_config = {
    "host": "localhost",
    "port": 3306,
    "user": "user_231p",
    "password": "pass_231",
    "database": "python_231",
    "charset": "utf8mb4",
    "collation": "utf8mb4_unicode_ci",
    "use_unicode": True,
}


def parse_user_date(raw_text: str) -> date | None:
    raw_text = raw_text.strip()
    for date_fmt in ("%Y-%m-%d", "%d.%m.%Y"):
        try:
            return datetime.strptime(raw_text, date_fmt).date()
        except ValueError:
            continue
    return None


def main():
    while True:
        raw_val = input("Введіть дату (РРРР-ММ-ДД або ДД.ММ.РРРР): ")
        picked_date = parse_user_date(raw_val)
        if picked_date is None:
            print("Помилкова дата. Перевірте формат та правильність значення.")
            continue
        break

    year_begin = date(picked_date.year, 1, 1)
    query = "SELECT DATEDIFF(%s, %s) AS days"

    conn = None
    cur = None
    try:
        conn = mysql.connector.connect(**db_config)
        cur = conn.cursor(dictionary=True)
        cur.execute(
            query,
            (
                picked_date.strftime("%Y-%m-%d"),
                year_begin.strftime("%Y-%m-%d"),
            ),
        )
        row_data = cur.fetchone()
        if isinstance(row_data, dict):
            days_count = row_data["days"]
            print(
                f"З початку {picked_date.year} року "
                f"({year_begin.strftime('%d.%m.%Y')}) до "
                f"{picked_date.strftime('%d.%m.%Y')} минуло {days_count} дн."
            )
    except mysql.connector.Error as ex:
        print(f"Помилка роботи з БД: {ex}")
    finally:
        if cur is not None:
            cur.close()
        if conn is not None:
            conn.close()


if __name__ == "__main__":
    main()
