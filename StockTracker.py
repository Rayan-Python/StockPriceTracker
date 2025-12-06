import matplotlib
matplotlib.use('TkAgg')

import matplotlib.pyplot as plt
import yfinance as yf
from colorama import init, Fore
import sys
import random

money = 0

init()

def starting_screen():
    running = True
    while running:
        print("📉Welcome to the Stock Price Analyzer!📈")
        print("1. View Apple (AAPL) stock chart")
        print("2. View Tesla (TSLA) stock chart")
        print("3. View Custom stock chart")
        print("4. Compare Stocks")
        print("6. Exit")
        input_1 = input("Choose an option (1-6): ")
        if input_1 == "1":
            apple()
        elif input_1 == "2":
            tesla()
        elif input_1 == "3":
            custom()
        elif input_1 == "4":
            compare()
        elif input_1 == "5":
            sys.exit("Goodbye")
def apple():
    date_apple_1 = input("Insert start date (##-##-## format, for example: 2025-10-01): ")
    date_apple_2 = input("Insert end date (##-##-## format, for example: 2025-10-31): ")
    data_apple_3 = input("Which price would you like to graph? (High, Low, Open, Close): ").capitalize()
    data_apple = yf.download("AAPL", start= date_apple_1, end = date_apple_2)
    plt.figure()
    plt.plot(data_apple.index, data_apple[f"{data_apple_3}"])
    plt.title(f"AAPL Stock Prices ({data_apple_3})||| {date_apple_1} - {date_apple_2}]")
    plt.xlabel("Date")
    plt.ylabel("Price ($)")
    plt.gcf().autofmt_xdate()
    plt.show()
    print("Done")


def tesla():
    data_tesla_1 = input("Insert end date (##-##-## format, for example: 2025-10-01): ")
    data_tesla_2 = input("Insert end date (##-##-## format, for example: 2025-10-31): ")
    data_tesla_3 = input("Which price would you like to graph? (High, Low, Open, Close): ").capitalize()
    data_tesla = yf.download("TSLA", start = data_tesla_1, end = data_tesla_2)
    print(data_tesla)
    plt.figure()
    plt.plot(data_tesla.index, data_tesla["Close"])
    plt.title(f"TSLA Stock Prices ({data_tesla_3})||| {data_tesla_1} - {data_tesla_2}")
    plt.xlabel("Date")
    plt.ylabel("Price ($)")
    plt.gcf().autofmt_xdate()
    plt.show()
    print("Done")

def custom():
    custom_name = input("Enter the stocks Ticker Symbol: ")
    custom_date_1 = input("Insert end date (##-##-## format, for example: 2025-10-01): ")
    custom_date_2 = input("Insert end date (##-##-## format, for example: 2025-10-31): ")
    data_custom_3 = input("Which price would you like to graph? (High, Low, Open, Close): ").capitalize()
    data_custom = yf.download(custom_name, start = custom_date_1, end = custom_date_2)
    plt.figure()
    plt.plot(data_custom.index, data_custom["Close"])
    plt.title(f"{custom_name} Stock Prices ({data_custom_3})||| {custom_date_1} - {custom_date_2}")
    plt.xlabel("Date")
    plt.ylabel("Price ($)")
    plt.gcf().autofmt_xdate()
    plt.show()
    print("Done")

def compare():
    #create custom color???
    compare_name_1 = input("Enter the stocks Ticker Symbol for the first stock: ")
    compare_name_2 = input("Enter the stocks Ticker Symbol for the second stock: ")

    compare_date_1 = input(f"Insert end date for {compare_name_1} & {compare_name_2} (##-##-## format, for example: 2025-10-01): ")
    compare_date_2 = input(f"Insert end date for {compare_name_1} & {compare_name_2}(##-##-## format, for example: 2025-10-31): ")
    data_compare_3 = input("Which price would you like to graph? (High, Low, Open, Close): ").capitalize()

    compare_1 = yf.download(compare_name_1, start = compare_date_1, end = compare_date_2)
    compare_2 = yf.download(compare_name_2, start = compare_date_1, end = compare_date_2)
    plt.figure()
    plt.plot(compare_1.index, compare_1["Close"], color = "green", label = "Apple")
    plt.plot(compare_2.index, compare_2["Close"], color = "black", label = "Tesla")
    plt.title(f"{compare_name_1} & {compare_name_2} Stock Prices ({data_compare_3})||| 10/01/25-10/31/25")
    plt.legend()
    plt.xlabel("Date")
    plt.ylabel("Price ($)")
    plt.gcf().autofmt_xdate()
    plt.show()
    print("Done")

starting_screen()

