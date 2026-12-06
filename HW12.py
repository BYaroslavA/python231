import json
import uuid
import mysql.connector


class UserDao:
    def __init__(self, config_file: str = "db.json"):
        try:
            with open(config_file, "r", encoding="utf-8") as file:
                db_cfg = json.load(file)
            self.db_connection = mysql.connector.connect(**db_cfg)
        except OSError as ex:
            print(f"Помилка читання конфігурації: {ex}")
            raise
        except mysql.connector.Error as ex:
            print(f"Помилка підключення до БД: {ex}")
            raise

    def _install_roles(self):
        sql = """CREATE TABLE IF NOT EXISTS user_roles (
            user_role_id          VARCHAR(32)  PRIMARY KEY,
            user_role_description VARCHAR(256) NOT NULL,
            user_role_privileges  CHAR(2)      NOT NULL DEFAULT '00'
        ) ENGINE = InnoDB,
          DEFAULT CHARSET = utf8mb4,
          COLLATE = utf8mb4_unicode_ci"""
        with self.db_connection.cursor() as cursor:
            cursor.execute(sql)
        print("Таблиця user_roles готова")

    def _install_users(self):
        sql = """CREATE TABLE IF NOT EXISTS users (
            user_id         CHAR(36)     PRIMARY KEY,
            user_name       VARCHAR(128) NOT NULL,
            user_email      VARCHAR(256) NOT NULL,
            user_created_at DATETIME     NOT NULL DEFAULT CURRENT_TIMESTAMP,
            user_deleted_at DATETIME     NULL
        ) ENGINE = InnoDB,
          DEFAULT CHARSET = utf8mb4,
          COLLATE = utf8mb4_unicode_ci"""
        with self.db_connection.cursor() as cursor:
            cursor.execute(sql)
        print("Таблиця users готова")

    def _install_user_data(self):
        sql = """CREATE TABLE IF NOT EXISTS user_data (
            user_data_id         CHAR(36)     PRIMARY KEY,
            user_id              CHAR(36)     NOT NULL,
            user_data_phone      VARCHAR(32)  NULL,
            user_data_work_email VARCHAR(256) NULL,
            user_data_telegram   VARCHAR(128) NULL,
            CONSTRAINT fk_user_data_user
                FOREIGN KEY (user_id) REFERENCES users(user_id)
                ON DELETE CASCADE
        ) ENGINE = InnoDB,
          DEFAULT CHARSET = utf8mb4,
          COLLATE = utf8mb4_unicode_ci"""
        with self.db_connection.cursor() as cursor:
            cursor.execute(sql)
        print("Таблиця user_data готова")

    def _seed_user_roles(self):
        sql = """INSERT INTO user_roles (
            user_role_id, user_role_description, user_role_privileges
        ) VALUES (%s, %s, %s)
        ON DUPLICATE KEY UPDATE
            user_role_description = VALUES(user_role_description),
            user_role_privileges  = VALUES(user_role_privileges)"""
        with self.db_connection.cursor() as cursor:
            cursor.executemany(sql, [
                ("admin", "Системний адміністратор", "99")
            ])
        self.db_connection.commit()
        print("Початкові ролі заповнено")

    def install(self):
        self._install_roles()
        self._install_users()
        self._install_user_data()
        self._seed_user_roles()

    def add_user(self, user_name: str, user_email: str) -> str:
        new_id = str(uuid.uuid4())
        sql = """INSERT INTO users (user_id, user_name, user_email)
                 VALUES (%s, %s, %s)"""
        with self.db_connection.cursor() as cursor:
            cursor.execute(sql, (new_id, user_name, user_email))
        self.db_connection.commit()
        return new_id

    def add_user_data(
        self,
        user_id: str,
        phone: str | None = None,
        work_email: str | None = None,
        telegram: str | None = None,
    ) -> str:
        data_id = str(uuid.uuid4())
        sql = """INSERT INTO user_data (
            user_data_id, user_id, user_data_phone, user_data_work_email, user_data_telegram
        ) VALUES (%s, %s, %s, %s, %s)"""
        with self.db_connection.cursor() as cursor:
            cursor.execute(sql, (data_id, user_id, phone, work_email, telegram))
        self.db_connection.commit()
        return data_id

    def get_user_data(self, user_id: str) -> dict | None:
        sql = """SELECT user_data_id, user_id, user_data_phone,
                        user_data_work_email, user_data_telegram
                 FROM user_data
                 WHERE user_id = %s"""
        with self.db_connection.cursor(dictionary=True) as cursor:
            cursor.execute(sql, (user_id,))
            return cursor.fetchone()

    def close(self):
        if self.db_connection is not None:
            self.db_connection.close()


def main():
    dao = UserDao()
    try:
        dao.install()

        uid = dao.add_user("Максим Бондар", "max.bondar@example.com")
        dao.add_user_data(
            user_id=uid,
            phone="+380671234567",
            work_email="m.bondar@company.ua",
            telegram="@max_bondar",
        )

        extra = dao.get_user_data(uid)
        print("Додаткові дані користувача:", extra)
    finally:
        dao.close()


if __name__ == "__main__":
    main()
