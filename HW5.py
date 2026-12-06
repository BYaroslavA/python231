def parse_cfg_line(raw_line: str) -> tuple[str, str] | None:
    raw_line = raw_line.strip()
    if not raw_line or raw_line.startswith('#') or raw_line.startswith(';'):
        return None

    sep_pos = -1
    for idx, ch in enumerate(raw_line):
        if ch in (':', '='):
            sep_pos = idx
            break

    if sep_pos == -1:
        return None

    param = raw_line[:sep_pos].strip()
    val_str = raw_line[sep_pos + 1:].lstrip()

    if not val_str:
        return param, ''

    if val_str[0] in ('"', "'"):
        q_mark = val_str[0]
        chars = []
        is_esc = False
        idx = 1
        while idx < len(val_str):
            ch = val_str[idx]
            if is_esc:
                chars.append(ch)
                is_esc = False
            elif ch == '\\':
                is_esc = True
            elif ch == q_mark:
                break
            else:
                chars.append(ch)
            idx += 1
        return param, ''.join(chars)
    else:
        for idx, ch in enumerate(val_str):
            if ch in ('#', ';'):
                val_str = val_str[:idx]
                break
        return param, val_str.strip()


def read_cfg(file_path: str) -> dict | None:
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            cfg = {}
            for raw_line in f:
                entry = parse_cfg_line(raw_line)
                if entry:
                    k, v = entry
                    cfg[k] = v
            return cfg
    except OSError as ex:
        print(f"read_cfg(): {ex}")
        return None


def write_cfg(file_path: str, cfg_data: dict) -> bool:
    try:
        with open(file_path, "w", encoding="utf-8") as f:
            for k, v in cfg_data.items():
                text_val = str(v)
                has_special = (
                    any(ch in text_val for ch in (':', '=', '#', ';', '"', "'"))
                    or text_val.startswith(' ')
                    or text_val.endswith(' ')
                )
                if has_special:
                    esc_val = text_val.replace('\\', '\\\\').replace('"', '\\"')
                    out_val = f'"{esc_val}"'
                else:
                    out_val = text_val
                f.write(f"{k} : {out_val}\n")
        return True
    except OSError as ex:
        print(f"write_cfg(): {ex}")
        return False


def main():
    sample_path = "data_sample.ini"
    saved_path = "data_saved.ini"

    sample_text = '''# Заголовок конфігурації
; Коментар через крапку з комою

host : 127.0.0.1 ; адреса сервера
port : 5432      # порт
user : dev_admin ; логін

pass_simple   : MyPass2026               ; звичайний пароль
pass_spaces   : "  spaces check test  "   ; пароль з пробілами
pass_colons   : "usr:key:pass:777"       ; пароль з двокрапками
pass_hashes   : "c#dev#key#hash"         ; пароль з '#'
pass_semicol  : "cmd;next;end;"          ; пароль з ';'
pass_all_spec : "  ::##;; secret! ;;##::  " ; спецсимволи
pass_escaped  : "quote\\"inside:pass;ok"  # екранування лапок
'''

    try:
        with open(sample_path, "w", encoding="utf-8") as out_f:
            out_f.write(sample_text)
    except OSError as ex:
        print(f"Помилка під час створення файлу: {ex}")
        return

    cfg = read_cfg(sample_path)
    if cfg is not None:
        for param, val in cfg.items():
            print(f"  {param:<15} = [{val}]")

        if write_cfg(saved_path, cfg):
            reloaded_cfg = read_cfg(saved_path)
            print(f"Перевірка збігу даних: {cfg == reloaded_cfg}")


if __name__ == '__main__':
    main()
