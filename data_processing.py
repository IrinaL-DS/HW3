def process_bmw_data(df, usd_rate=1.32):
    """
    Выполняет конвертацию миль в км и фунтов в доллары.
    """
    if df is None:
        return None
    
    # Копируем датафрейм, чтобы не менять оригинал
    processed_df = df.copy()
    
    # Конвертация миль в километры
    processed_df['mileage_km'] = (processed_df['mileage'] * 1.60934).round(1)
    
    # Конвертация фунтов в доллары
    processed_df['price_usd'] = (processed_df['price'] * usd_rate).round(0).astype(int)
    
    print("Данные успешно обработаны: добавлены колонки mileage_km и price_usd.")
    return processed_df