# Выполнил: Заплатин Артём, группа СПИС-204

import tkinter
from tkinter import ttk

# 1. Главное окно
root = tkinter.Tk()
root.title("1. Главное окно — Заплатин Артём")
root.geometry("400x300")
root.mainloop()

# 2. Метка (Label)
root = tkinter.Tk()
root.title("2. Метка")
root.geometry("400x200")
welcome_label = tkinter.Label(
    root,
    text="Привет, студенты!",
    font=("Helvetica", 16),
    fg="blue",
)
welcome_label.pack(pady=40)
root.mainloop()

# 3. Кнопка (Button)
root = tkinter.Tk()
root.title("3. Кнопка")
root.geometry("400x200")
my_button = tkinter.Button(root, text="Нажми меня", bg="lightgray")
my_button.pack(pady=40)
root.mainloop()

# 4. Однострочное поле (Entry)
root = tkinter.Tk()
root.title("4. Однострочное поле")
root.geometry("400x200")
user_entry = tkinter.Entry(root, width=25, font=("Arial", 12))
user_entry.pack(pady=20)
submit_btn = tkinter.Button(root, text="Показать")
submit_btn.pack()
root.mainloop()

# 5. Флажок (Checkbutton)
root = tkinter.Tk()
root.title("5. Флажок")
root.geometry("400x200")
is_checked = tkinter.IntVar()
agree_check = tkinter.Checkbutton(root, text="Согласен", variable=is_checked)
agree_check.pack(pady=40)
root.mainloop()

# 6. Переключатель (Radiobutton)
root = tkinter.Tk()
root.title("6. Переключатель")
root.geometry("400x250")
selected_option = tkinter.StringVar(value="Python")
rb1 = tkinter.Radiobutton(
    root, text="Python", variable=selected_option, value="Python"
)
rb2 = tkinter.Radiobutton(
    root, text="C++", variable=selected_option, value="C++"
)
rb3 = tkinter.Radiobutton(root, text="C#", variable=selected_option, value="C#")
rb1.pack(anchor="w", padx=20, pady=5)
rb2.pack(anchor="w", padx=20, pady=5)
rb3.pack(anchor="w", padx=20, pady=5)
root.mainloop()

# 7. Список (Listbox)
root = tkinter.Tk()
root.title("7. Список")
root.geometry("400x250")
my_listbox = tkinter.Listbox(root, selectmode="single")
my_listbox.pack(pady=20)
languages = ["Python", "C++", "Java"]
for lang in languages:
    my_listbox.insert(tkinter.END, lang)
root.mainloop()

# 8. Полоса прокрутки (Scrollbar)
root = tkinter.Tk()
root.title("8. Полоса прокрутки")
root.geometry("400x250")
frame = tkinter.Frame(root)
frame.pack(pady=20)
scrollbar = tkinter.Scrollbar(frame, orient="vertical")
listbox = tkinter.Listbox(frame, yscrollcommand=scrollbar.set)
scrollbar.config(command=listbox.yview)
scrollbar.pack(side="right", fill="y")
listbox.pack(side="left")
for i in range(1, 21):
    listbox.insert(tkinter.END, f"Элемент {i}")
root.mainloop()

# 9. Ползунок (Scale)
root = tkinter.Tk()
root.title("9. Ползунок")
root.geometry("400x200")
volume_scale = tkinter.Scale(
    root, from_=0, to=100, orient=tkinter.HORIZONTAL
)
volume_scale.pack(pady=40, fill="x", padx=20)
root.mainloop()

# 10. Счетчик (Spinbox)
root = tkinter.Tk()
root.title("10. Счетчик")
root.geometry("400x200")
months_spin = tkinter.Spinbox(
    root, values=("Сентябрь", "Октябрь", "Ноябрь"), wrap=True
)
months_spin.pack(pady=40)
root.mainloop()

# 11. Рамка (Frame)
root = tkinter.Tk()
root.title("11. Рамка")
root.geometry("400x200")
top_frame = tkinter.Frame(root, bd=2, relief="groove", padx=10, pady=10)
top_frame.pack(pady=40)
btn1 = tkinter.Button(top_frame, text="Левая")
btn1.pack(side="left")
root.mainloop()

# 12. Рамка с заголовком (LabelFrame)
root = tkinter.Tk()
root.title("12. Рамка с заголовком")
root.geometry("400x200")
settings_group = tkinter.LabelFrame(
    root, text="Настройки звука", padx=10, pady=10
)
settings_group.pack(pady=20, fill="both", expand=True, padx=15)
ch1 = tkinter.Checkbutton(settings_group, text="Включить эффекты")
ch1.pack(anchor="w")
root.mainloop()

# 13. Холст (Canvas)
root = tkinter.Tk()
root.title("13. Холст")
root.geometry("400x250")
canvas = tkinter.Canvas(root, width=300, height=200, bg="white")
canvas.pack(pady=10)
canvas.create_line(0, 0, 300, 200, fill="red")
canvas.create_rectangle(50, 50, 150, 150, fill="blue")
root.mainloop()

# 14. Меню (Menu)
root = tkinter.Tk()
root.title("14. Меню")
root.geometry("400x200")
main_menu = tkinter.Menu(root)
root.config(menu=main_menu)
file_menu = tkinter.Menu(main_menu, tearoff=0)
file_menu.add_command(label="Новый файл")
main_menu.add_cascade(label="Файл", menu=file_menu)
root.mainloop()

# 15. Дочернее окно (Toplevel)
root = tkinter.Tk()
root.title("15. Дочернее окно")
root.geometry("400x200")
btn = tkinter.Button(
    root,
    text="Открыть настройки",
    command=lambda: [
        settings_win := tkinter.Toplevel(root),
        settings_win.title("Настройки"),
        settings_win.geometry("200x150"),
        settings_win.grab_set(),
    ],
)
btn.pack(pady=50)
root.mainloop()

# 16. Вкладки (Notebook)
root = tkinter.Tk()
root.title("16. Вкладки")
root.geometry("400x200")
notebook = ttk.Notebook(root)
notebook.pack(fill="both", expand=True)
tab1 = ttk.Frame(notebook)
notebook.add(tab1, text="Основное")
lbl1 = ttk.Label(tab1, text="Контент")
lbl1.pack(pady=20)
root.mainloop()

# 17. Индикатор выполнения (Progressbar)
root = tkinter.Tk()
root.title("17. Индикатор выполнения")
root.geometry("400x200")
progress = ttk.Progressbar(
    root, orient="horizontal", length=200, mode="determinate"
)
progress.pack(pady=40)
progress["value"] += 90
root.mainloop()

# 18. Выпадающий список (Combobox)
root = tkinter.Tk()
root.title("18. Выпадающий список")
root.geometry("400x200")
combo = ttk.Combobox(root, values=["Москва", "Санкт-Петербург"])
combo.current(0)
combo.pack(pady=40)
root.mainloop()

# 19. Таблица (Treeview)
root = tkinter.Tk()
root.title("19. Таблица")
root.geometry("400x200")
columns = ("name", "age")
tree = ttk.Treeview(root, columns=columns, show="headings")
tree.heading("name", text="Имя")
tree.heading("age", text="Возраст")
tree.insert("", tkinter.END, values=("Иван", 20))
tree.pack(fill="both", expand=True)
root.mainloop()
