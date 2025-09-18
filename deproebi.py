#CP3ToP >>> gsssus

import tkinter as tk
from tkinter import ttk, messagebox

# Конфигурация стиля (не работает)
PSYCHO_STYLE = {
    "bg": "#000000",
    "fg": "#00ff00",
    "font": ("Consolas", 12)
}

RISK_LEVELS = {
    "🥹 Хомяк-ипотечник": {"buy_slip": 15, "sell_slip": 25, "color": "#00ff00"},
    "😐 Еблан на вкладе в банке": {"buy_slip": 10, "sell_slip": 20, "color": "#ffff00"},
    "😎 Чилловый парень": {"buy_slip": 7, "sell_slip": 15, "color": "#ff9900"},
    "🔥 Криптозадрот": {"buy_slip": 5, "sell_slip": 10, "color": "#ff0000"},
    "💀 Сон для слабых": {"buy_slip": 3, "sell_slip": 5, "color": "#ff00ff"}
}

TEST_CASES = [
    {
        "name": "🔥 поебота раз 🔥",
        "buy_price": 7.45,
        "sell_price": 7.50,
        "balance": 50
    },
    {
        "name": "💩 Щиток 💩",
        "buy_price": 0.00000015,
        "sell_price": 0.00000020,
        "balance": 50
    },
    {
        "name": "🚀 Рагпул очередной 🚀",
        "buy_price": 0.00000001,
        "sell_price": 0.00000002,
        "balance": 50
    }
]

def load_test_case(event):
    case = testcase_combobox.get()
    for tc in TEST_CASES:
        if tc["name"] == case:
            buy_price_entry.delete(0, tk.END)
            buy_price_entry.insert(0, str(tc["buy_price"]))
            sell_price_entry.delete(0, tk.END)
            sell_price_entry.insert(0, str(tc["sell_price"]))
            balance_entry.delete(0, tk.END)
            balance_entry.insert(0, str(tc["balance"]))
            break

def calculate():
    try:
        risk_level = risk_combobox.get()
        initial_balance = float(balance_entry.get())
        target_buy = float(buy_price_entry.get().replace(",", "."))
        target_sell = float(sell_price_entry.get().replace(",", "."))
        buy_slip = float(slippage_buy_entry.get().replace(",", ".")) / 100
        sell_slip = float(slippage_sell_entry.get().replace(",", ".")) / 100

        # Проверка на пересечение диапазонов
        buy_max = target_buy * (1 + buy_slip)
        sell_min = target_sell * (1 - sell_slip)
        
        if sell_min <= buy_max and risk_level != "💀 Местный даунич":
            messagebox.showerror(
                "СТОП!",
                "Диапазоны пересекаются!\n" 
                "Хочешь потерять всё? Выбери высший уровень риска!",
                icon="warning"
            )
            #return

        # Рассчет максимальных убытков
        worst_buy = buy_max
        worst_sell = sell_min
        blockchain_fee = 0.06
        buy_amount = (initial_balance - blockchain_fee) / worst_buy * 0.99
        worst_revenue = buy_amount * worst_sell * 0.99
        max_loss = initial_balance - worst_revenue
        
        # Проверка на максимальный допустимый убыток
        if max_loss > 0.5 and risk_level != "💀 Местный даунич":
            messagebox.showerror(
                "СЛИШКОМ РИСКОВАННО!",
                f"Максимальный убыток: {max_loss:.2f} TON\n"
                "Снизь риск или выбери высший уровень!",
                icon="error"
            )
           # return

        # Основные расчеты
        actual_buy = target_buy * (1 - buy_slip)
        actual_sell = target_sell * (1 + sell_slip)
        buy_amount = (initial_balance - blockchain_fee) / actual_buy * 0.99
        revenue = buy_amount * actual_sell * 0.99
        profit = revenue - initial_balance
        
        # Форматирование результата
        result = (
            f"▬▬▬▬▬▬▬ {risk_level} ▬▬▬▬▬▬▬\n"
            f"► Макс. убыток: {max_loss:.2f} TON\n"
            f"► Прибыль: {profit:.8f} TON\n"
            f"► Диапазон покупки: {actual_buy:.8f} - {buy_max:.8f}\n"
            f"► Диапазон продажи: {sell_min:.8f} - {actual_sell:.8f}\n"
        )
        
        if profit < 0:
            result += "\n⚰️ ТЫ В МИНУСЕ! НАДЕЮСЬ, ТЫ ПОНЯЛ ЧТО ДЕЛАЕШЬ!"
        elif profit < 0.0000001:
            result += "\n🦐 ПРИБЫЛЬ МЕНЬШЕ ПЫЛИ! ТЫ ГЕНИЙ МИКРОСКОПИЧЕСКИХ СДЕЛОК!"
        
        result_label.config(text=result)
        
    except Exception as e:
        messagebox.showerror("Ошибка", f"Чел, ты что-то попутал: {str(e)}")

def update_slippage(event):
    level = risk_combobox.get()
    slippage_buy_entry.delete(0, tk.END)
    slippage_buy_entry.insert(0, RISK_LEVELS[level]["buy_slip"])
    slippage_sell_entry.delete(0, tk.END)
    slippage_sell_entry.insert(0, RISK_LEVELS[level]["sell_slip"])
    risk_label.config(bg=RISK_LEVELS[level]["color"])

# Основное окно
root = tk.Tk()
root.title("🚀🌚💣 ЛУДОМАНСКИЙ ТЕРМИНАЛ v666 💣🌚🚀")
root.geometry("1000x700")
root.config(bg="#000000")

# Левый сайдбар
left_frame = tk.Frame(root, bg="#000000")
left_frame.pack(side=tk.LEFT, fill=tk.Y, padx=10, pady=10)

# Элементы управления
tk.Label(left_frame, text="🎰 ТЕСТОВЫЕ КЕЙСЫ:", fg="#00ff00", bg="#000000", font=("Consolas", 12)).pack(pady=5)
testcase_combobox = ttk.Combobox(left_frame, values=[tc["name"] for tc in TEST_CASES])
testcase_combobox.pack(pady=5)
testcase_combobox.bind("<<ComboboxSelected>>", load_test_case)

tk.Label(left_frame, text="Уровень риска:", fg="#00ff00", bg="#000000", font=("Consolas", 12)).pack(pady=5)
risk_combobox = ttk.Combobox(left_frame, values=list(RISK_LEVELS.keys()))
risk_combobox.current(0)
risk_combobox.pack(pady=5)
risk_combobox.bind("<<ComboboxSelected>>", update_slippage)

tk.Label(left_frame, text="Начальный баланс (TON):", fg="#00ff00", bg="#000000", font=("Consolas", 12)).pack(pady=5)
balance_entry = tk.Entry(left_frame, bg="#333333", fg="#00ff00", insertbackground="#00ff00")
balance_entry.insert(0, "50")
balance_entry.pack(pady=5)

tk.Label(left_frame, text="Цена покупки:", fg="#00ff00", bg="#000000", font=("Consolas", 12)).pack(pady=5)
buy_price_entry = tk.Entry(left_frame, bg="#333333", fg="#00ff00", insertbackground="#00ff00")
buy_price_entry.pack(pady=5)

tk.Label(left_frame, text="Проскальзывание покупки (%):", fg="#00ff00", bg="#000000", font=("Consolas", 12)).pack(pady=5)
slippage_buy_entry = tk.Entry(left_frame, bg="#333333", fg="#00ff00", insertbackground="#00ff00")
slippage_buy_entry.pack(pady=5)

tk.Label(left_frame, text="Цена продажи:", fg="#00ff00", bg="#000000", font=("Consolas", 12)).pack(pady=5)
sell_price_entry = tk.Entry(left_frame, bg="#333333", fg="#00ff00", insertbackground="#00ff00")
sell_price_entry.pack(pady=5)

tk.Label(left_frame, text="Проскальзывание продажи (%):", fg="#00ff00", bg="#000000", font=("Consolas", 12)).pack(pady=5)
slippage_sell_entry = tk.Entry(left_frame, bg="#333333", fg="#00ff00", insertbackground="#00ff00")
slippage_sell_entry.pack(pady=5)

tk.Button(left_frame, text="ВЗЛЕТАЕМ!!!", command=calculate, 
         bg="black", fg="white", font=("Consolas", 14)).pack(pady=20)

# Правая панель
right_frame = tk.Frame(root, bg="#000000")
right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=10, pady=10)

risk_label = tk.Label(right_frame, text="УРОВЕНЬ РИСКА", font=("Consolas", 18), 
                     bg="#00ff00", fg="black")
risk_label.pack(fill=tk.X, pady=10)

result_label = tk.Label(right_frame, text="", justify=tk.LEFT, fg="#00ff00", bg="#000000", font=("Consolas", 12))
result_label.pack(fill=tk.BOTH, expand=True)

# Тестовые кейсы в углу
test_cases_label = tk.Label(root, text="\n".join([tc["name"] for tc in TEST_CASES]), 
                            fg="#00ff00", bg="#000000", font=("Consolas", 10), justify=tk.LEFT)
test_cases_label.place(relx=0.95, rely=0.05, anchor="ne")

# Запуск
update_slippage(None)
root.mainloop()
