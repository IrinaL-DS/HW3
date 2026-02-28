import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import sqlite3

def plot_top_models_by_price(db_name='bmw_analytics.db'):
    """Топ-10 самых дорогих моделей (средняя цена)"""
    conn = sqlite3.connect(db_name)
    query = "SELECT model, avg_price_usd FROM model_stats ORDER BY avg_price_usd DESC LIMIT 10"
    df = pd.read_sql(query, conn)
    conn.close()

    plt.figure(figsize=(12, 6))
    # Обновленная строка без предупреждений:
    sns.barplot(x='avg_price_usd', y='model', data=df, hue='model', palette='viridis', legend=False)
    
    plt.title('Топ-10 моделей BMW по средней цене ($)')
    plt.xlabel('Средняя цена ($)')
    plt.ylabel('Модель')
    plt.show()

def plot_top_models_by_price(db_name='bmw_analytics.db'):
    """Топ-10 самых дорогих моделей (средняя цена)"""
    conn = sqlite3.connect(db_name)
    query = "SELECT model, avg_price_usd FROM model_stats ORDER BY avg_price_usd DESC LIMIT 10"
    df = pd.read_sql(query, conn)
    conn.close()

    plt.figure(figsize=(12, 6))
    sns.barplot(x='avg_price_usd', y='model', data=df, palette='viridis')
    plt.title('Топ-10 моделей BMW по средней цене ($)')
    plt.xlabel('Средняя цена ($)')
    plt.ylabel('Модель')
    plt.show()

def plot_mileage_vs_price(db_name='bmw_analytics.db'):
    """Зависимость цены от пробега (Scatter plot)"""
    conn = sqlite3.connect(db_name)
    # Берем выборку, чтобы график не перегружался
    df = pd.read_sql("SELECT mileage_km, price_usd FROM cars LIMIT 2000", conn)
    conn.close()

    plt.figure(figsize=(10, 6))
    sns.scatterplot(x='mileage_km', y='price_usd', data=df, alpha=0.5, color='orange')
    plt.title('Зависимость цены от пробега (км)')
    plt.xlabel('Пробег (км)')
    plt.ylabel('Цена ($)')
    plt.show()

def plot_fuel_type_distribution(db_name='bmw_analytics.db'):
    conn = sqlite3.connect(db_name)
    df = pd.read_sql("SELECT fuelType, COUNT(*) as count FROM cars GROUP BY fuelType", conn)
    conn.close()
    plt.figure(figsize=(8, 8))
    plt.pie(df['count'], labels=df['fuelType'], autopct='%1.1f%%', startangle=140, colors=sns.color_palette('pastel'))
    plt.title('Доля типов топлива в датасете BMW')
    plt.show()