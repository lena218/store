from tkinter import *
from tkinter import messagebox


products = [
    ("Хлеб", 60),
    ("Молоко", 110),
    ("Яблоки", 140),
    ("Чай", 200),
    ("Сыр", 320),
]


def shop_window():
    window = Toplevel(root)
    window.title("Задача 1. Магазин")
    window.geometry("460x340")

    Label(window, text="Магазин", font=("Arial", 18)).grid(
        row=0, column=0, columnspan=3, pady=12
    )
    Label(window, text="Товар").grid(row=1, column=0, padx=12)
    Label(window, text="Цена").grid(row=1, column=1)
    Label(window, text="Количество").grid(row=1, column=2)

    flags = []
    entries = []

    for index, (name, price) in enumerate(products, start=2):
        flag = BooleanVar(value=False)
        Checkbutton(window, text=name, variable=flag).grid(
            row=index, column=0, sticky=W, padx=15, pady=5
        )
        Label(window, text=f"{price} руб.").grid(row=index, column=1, padx=12)
        entry = Entry(window, width=10)
        entry.insert(0, "1")
        entry.grid(row=index, column=2, padx=12)
        flags.append(flag)
        entries.append(entry)

    result = Label(window, text="Сумма: 0 руб.", font=("Arial", 13))

    def calculate():
        total = 0
        for index, (_, price) in enumerate(products):
            if flags[index].get():
                value = entries[index].get().strip()
                try:
                    count = int(value)
                    if count <= 0:
                        raise ValueError
                except ValueError:
                    messagebox.showerror(
                        "Ошибка", "Введите положительное целое количество",
                        parent=window
                    )
                    return
                total += price * count
        result.config(text=f"Сумма: {total} руб.")

    Button(window, text="Сумма", width=15, command=calculate).grid(
        row=7, column=0, columnspan=3, pady=14
    )
    result.grid(row=8, column=0, columnspan=3)


def basket_window():
    window = Toplevel(root)
    window.title("Задача 2. Корзина")
    window.geometry("570x350")

    Label(window, text="Товары", font=("Arial", 14)).grid(row=0, column=0, pady=12)
    Label(window, text="Корзина", font=("Arial", 14)).grid(row=0, column=2)

    goods = Listbox(window, selectmode=MULTIPLE, exportselection=False, width=22, height=11)
    cart = Listbox(window, selectmode=MULTIPLE, exportselection=False, width=22, height=11)
    goods.grid(row=1, column=0, padx=15)
    cart.grid(row=1, column=2, padx=15)

    for name, _ in products:
        goods.insert(END, name)

    def add_to_cart(event=None):
        for index in goods.curselection():
            cart.insert(END, goods.get(index))
        goods.selection_clear(0, END)

    def remove_from_cart(event=None):
        for index in reversed(cart.curselection()):
            cart.delete(index)

    buttons = Frame(window)
    buttons.grid(row=1, column=1, padx=4)
    Button(buttons, text="Добавить →", command=add_to_cart).pack(pady=10)
    Button(buttons, text="← Убрать", command=remove_from_cart).pack(pady=10)

    goods.bind("<Double-Button-1>", add_to_cart)
    cart.bind("<Double-Button-1>", remove_from_cart)

    Label(
        window,
        text="Выделите один или несколько товаров и нажмите кнопку. Можно использовать двойной щелчок.",
        wraplength=520
    ).grid(row=2, column=0, columnspan=3, pady=18)


root = Tk()
root.title("Лабораторная работа №6")
root.geometry("370x220")

Label(root, text="Лабораторная работа №6", font=("Arial", 16)).pack(pady=18)
Button(root, text="Задача 1. Магазин", width=26, command=shop_window).pack(pady=8)
Button(root, text="Задача 2. Корзина", width=26, command=basket_window).pack(pady=8)
Button(root, text="Выход", width=26, command=root.destroy).pack(pady=8)

root.mainloop()
