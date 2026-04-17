import api_client
import storage


def validate_currency_code(code: str, available_rates: dict) -> bool:
    """Проверяет наличие кода валюты в списке доступных курсов."""
    if code not in available_rates:
        print(f"Ошибка: Валюта '{code}' не найдена.")
        print(f"Доступные валюты: {', '.join(list(available_rates.keys())[:10])}...")
        return False
    return True


def convert_amount(rates: dict) -> None:
    """Логика конвертации суммы."""
    print("\n--- Конвертер ---")
    from_curr = input("Из какой валюты (например, USD): ").strip().upper()
    to_curr = input("В какую валюту (например, RUB): ").strip().upper()

    if not validate_currency_code(from_curr, rates) or \
       not validate_currency_code(to_curr, rates):
        return

    try:
        amount = float(input(f"Сумма в {from_curr}: "))
        result = amount * (rates[to_curr] / rates[from_curr])
        print(f"Результат: {amount} {from_curr} = {result:.4f} {to_curr}")
    except ValueError:
        print("Ошибка: Введите корректное число.")


def main():
    # 1. Ввод базовой валюты
    base_currency = input("Введите базовую валюту (например, USD): ").strip().upper()

    data = None
    source = ""

    # 2. Попытка загрузить из кэша
    if storage.is_cache_fresh():
        cached_data = storage.read_from_file()
        # Проверяем, что кэш актуален именно для запрошенной базы
        if cached_data and cached_data.get("base_code") == base_currency:
            data = cached_data
            source = "кэша (файл)"

    # 3. Если кэша нет или он неактуален — запрос в API
    if not data:
        print(f"Запрос данных для {base_currency} из интернета...")
        try:
            data = api_client.get_currency_rates(base_currency)
            storage.save_to_file(data)  # Обновляем файл
            source = "API"
        except Exception as e:
            print(f"Не удалось получить данные: {e}")
            # Fallback: пробуем прочитать старый файл, даже если он просрочен
            print("Попытка использовать устаревшие данные...")
            old_data = storage.read_from_file()
            if old_data:
                data = old_data
                source = "устаревший кэш (офлайн)"
            else:
                print("Нет доступных данных. Завершение работы.")
                return

    # 4. Вывод основной информации
    print(f"\nДанные загружены (источник: {source}).")
    print(f"База: {data.get('base_code')}")
    print(f"Обновлено: {data.get('time_last_update_utc')}")

    rates = data.get("conversion_rates", {})

    # Вывод курсов RUB, EUR, GBP
    target_currencies = ["RUB", "EUR", "GBP"]
    print(f"\nКурсы по отношению к {base_currency}:")
    for curr in target_currencies:
        if curr in rates:
            print(f"1 {base_currency} = {rates[curr]:.4f} {curr}")
        else:
            print(f"Валюта {curr} недоступна.")

    # 5. Конвертер (цикл)
    while True:
        action = input("\nХотите конвертировать сумму? (y/n): ").strip().lower()
        if action == 'y':
            convert_amount(rates)
        elif action == 'n':
            break
        else:
            print("Пожалуйста, введите 'y' или 'n'.")


if __name__ == "__main__":
    main()