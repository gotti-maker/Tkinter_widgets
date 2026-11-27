# Выполнил: Заплатин Артём, группа СПИС-204

import tkinter
from tkinter import ttk

# 1. Главное окно (одно общее для всего приложения)
root = tkinter.Tk()
root.title("Сборник 19 виджетов — Заплатин Артём (СПИС-204)")
root.geometry("650x500")

# 14. Меню (Menu) — крепится к главному окну
main_menu = tkinter.Menu(root)
root.config(menu=main_menu)
file_menu = tkinter.Menu(main_menu, tearoff=0)
file_menu.add_command(label="Новый файл")
file_menu.add_separator()
file_menu.add_command(label="Выход", command=root.quit)
main_menu.add_cascade(label="Файл", menu=file_menu)

# 16. Вкладки (Notebook) — основа для объединения всех примеров
notebook = ttk.Notebook(root)
notebook.pack(fill="both", expand=True, padx=10, pady=10)

# ==========================================
# ВКЛАДКА 1: Текст, кнопки и ввод
# ==========================================
tab1 = ttk.Frame(notebook)
notebook.add(tab1, text="1. Текст и ввод")

# 2. Метка (Label)
welcome_label = tkinter.Label(
    tab1,
    text="Привет, студенты!",
    font=("Helvetica", 16),
    fg="blue",
)
welcome_label.pack(pady=10)

# 4. Однострочное поле (Entry) + 3. Кнопка (Button)
user_entry = tkinter.Entry(tab1, width=25, font=("Arial", 12))
user_entry.pack(pady=5)

def show_entry_text():
    if user_entry.get():
        welcome_label.config(text=user_entry.get())

submit_btn = tkinter.Button(tab1, text="Показать", command=show_entry_text)
submit_btn.pack(pady=5)

my_button = tkinter.Button(tab1, text="Нажми меня", bg="lightgray")
my_button.pack(pady=10)

# 11. Рамка (Frame)
top_frame = tkinter.Frame(tab1, bd=2, relief="groove", padx=10, pady=10)
top_frame.pack(pady=10)
btn1 = tkinter.Button(top_frame, text="Левая")
btn1.pack(side="left")

# 15. Дочернее окно (Toplevel)
btn_settings = tkinter.Button(
    tab1,
    text="Открыть настройки",
    command=lambda: [
        settings_win := tkinter.Toplevel(root),
        settings_win.title("Настройки"),
        settings_win.geometry("200x150"),
        settings_win.grab_set(),
    ],
)
btn_settings.pack(pady=15)


# ==========================================
# ВКЛАДКА 2: Выбор и переключатели
# ==========================================
tab2 = ttk.Frame(notebook)
notebook.add(tab2, text="2. Выбор")

# 5. Флажок (Checkbutton)
is_checked = tkinter.IntVar()
agree_check = tkinter.Checkbutton(tab2, text="Согласен", variable=is_checked)
agree_check.pack(pady=10)

# 12. Рамка с заголовком (LabelFrame) + 6. Переключатель (Radiobutton)
settings_group = tkinter.LabelFrame(
    tab2, text="Настройки звука / Язык", padx=10, pady=10
)
settings_group.pack(pady=10, fill="x", padx=20)

ch1 = tkinter.Checkbutton(settings_group, text="Включить эффекты")
ch1.pack(anchor="w")

selected_option = tkinter.StringVar(value="Python")
rb1 = tkinter.Radiobutton(settings_group, text="Python", variable=selected_option, value="Python")
rb2 = tkinter.Radiobutton(settings_group, text="C++", variable=selected_option, value="C++")
rb3 = tkinter.Radiobutton(settings_group, text="C#", variable=selected_option, value="C#")
rb1.pack(anchor="w", padx=10, pady=2)
rb2.pack(anchor="w", padx=10, pady=2)
rb3.pack(anchor="w", padx=10, pady=2)

# 18. Выпадающий список (Combobox)
combo = ttk.Combobox(tab2, values=["Москва", "Санкт-Петербург"])
combo.current(0)
combo.pack(pady=10)

# 10. Счетчик (Spinbox)
months_spin = tkinter.Spinbox(
    tab2, values=("Сентябрь", "Октябрь", "Ноябрь"), wrap=True
)
months_spin.pack(pady=10)


# ==========================================
# ВКЛАДКА 3: Списки и таблица
# ==========================================
tab3 = ttk.Frame(notebook)
notebook.add(tab3, text="3. Списки и таблица")

lists_container = tkinter.Frame(tab3)
lists_container.pack(pady=10)

# 7. Список (Listbox)
my_listbox = tkinter.Listbox(lists_container, selectmode="single", height=6)
my_listbox.pack(side="left", padx=15)
languages = ["Python", "C++", "Java"]
for lang in languages:
    my_listbox.insert(tkinter.END, lang)

# 8. Полоса прокрутки (Scrollbar) + Listbox
scroll_frame = tkinter.Frame(lists_container)
scroll_frame.pack(side="left", padx=15)
scrollbar = tkinter.Scrollbar(scroll_frame, orient="vertical")
listbox = tkinter.Listbox(scroll_frame, yscrollcommand=scrollbar.set, height=6)
scrollbar.config(command=listbox.yview)
scrollbar.pack(side="right", fill="y")
listbox.pack(side="left")
for i in range(1, 21):
    listbox.insert(tkinter.END, f"Элемент {i}")

# 19. Таблица (Treeview)
columns = ("name", "age")
tree = ttk.Treeview(tab3, columns=columns, show="headings", height=5)
tree.heading("name", text="Имя")
tree.heading("age", text="Возраст")
tree.insert("", tkinter.END, values=("Иван", 20))
tree.pack(fill="both", expand=True, padx=20, pady=10)


# ==========================================
# ВКЛАДКА 4: Шкалы и графика
# ==========================================
tab4 = ttk.Frame(notebook)
notebook.add(tab4, text="4. Шкалы и холст")

# 9. Ползунок (Scale)
volume_scale = tkinter.Scale(
    tab4, from_=0, to=100, orient=tkinter.HORIZONTAL
)
volume_scale.pack(pady=10, fill="x", padx=20)

# 17. Индикатор выполнения (Progressbar)
progress = ttk.Progressbar(
    tab4, orient="horizontal", length=200, mode="determinate"
)
progress.pack(pady=10)
progress["value"] += 90

# 13. Холст (Canvas)
canvas = tkinter.Canvas(tab4, width=300, height=200, bg="white")
canvas.pack(pady=10)
canvas.create_line(0, 0, 300, 200, fill="red")
canvas.create_rectangle(50, 50, 150, 150, fill="blue")

# Единый цикл запуска в самом конце
root.mainloop()
