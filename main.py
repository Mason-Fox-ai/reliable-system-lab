import datetime

def log_system_start():
    # Получаем текущее время
    now = datetime.datetime.now()
    # Формируем строку сообщения
    log_message = f"System started at [{now.strftime('%Y-%m-%d %H:%M:%S')}]\n"
    
    # Записываем в файл system.log (режим 'a' — дозапись)
    with open("system.log", "a") as log_file:
        log_file.write(log_message)

def main():
    # Имитируем критическую ошибку (деление на ноль)
    error_trigger = 1 / 0 
    print("System OK")

if __name__ == "__main__":
    main()