from tkinter import *
from tkinter import messagebox, filedialog


def checge_theme(theme):
    text_fild['bg'] = view_colors[theme]['text_bg']
    text_fild['fg'] = view_colors[theme]['text_fg']
    text_fild['insertbackground'] = view_colors[theme]['cursor']
    text_fild['selectbackground'] = view_colors[theme]['select_bg']

def checge_font(font):
    text_fild['font'] = fonts[font]['font']

def notepad_exit():
    answer = messagebox.askokcancel('Выход', 'Вы точно хотите выйти?')
    if answer:
        root.destroy()

def open_file():
    file_path = filedialog.askopenfilename(title='Выбор файла', filetypes=(('Текстовые документы (*.txt)', '*.txt'), ('Все файлы', '*.* ')))
    if file_path:
        text_fild.delete('1.0', END)
        text_fild.insert('1.0', open(file_path, encoding='utf-8').read())

def save_file():
    file_path = filedialog.asksaveasfilename(filetypes=(('Текстовые документы (*.txt)', '*.txt'), ('Все файлы', '*.* ')))
    f = open(file_path, 'w', encoding='utf-8')
    text = text_fild.get('1.0', END)
    f.write(text)
    f.close()



root = Tk()
root.geometry('600x700')
root.title('Текстовый редактор')

main_menu = Menu(root)

# Файл
file_menu = Menu(main_menu, tearoff=0)
file_menu.add_command(label='Открыть', command=open_file)
file_menu.add_command(label='Сохранить', command=save_file)
file_menu.add_separator()
file_menu.add_command(label='Закрыть', command=notepad_exit)
view_menu = Menu(main_menu, tearoff=0)

# Вид
view_menu = Menu(main_menu, tearoff=0)
view_menu_sub = Menu(view_menu, tearoff=0)
font_menu_sub = Menu(view_menu, tearoff=0)
view_menu_sub.add_command(label='Темная', command=lambda: checge_theme('dark'))
view_menu_sub.add_command(label='Светлая', command=lambda: checge_theme('light'))
view_menu.add_cascade(label='Тема', menu=view_menu_sub)

font_menu_sub.add_command(label='Arial', command=lambda: checge_font('Arial'))
font_menu_sub.add_command(label='Comic Sans MS', command=lambda: checge_font('Comic Sans MS'))
font_menu_sub.add_command(label='Times New Roman', command=lambda: checge_font('Times New Roman'))
view_menu.add_cascade(label='Шрифт', menu=font_menu_sub)

# Добавление списков меню
main_menu.add_cascade(label='Файл', menu=file_menu)
main_menu.add_cascade(label='Вид', menu=view_menu)

root.config(menu=main_menu)

f_text = Frame(root)
f_text.pack(fill=BOTH, expand=1)

view_colors = {
    'dark':{'text_bg': 'black',
        'text_fg': 'lime',
        'cursor': 'lime',
        'select_bg': 'lime',},
    'light':{'text_bg': 'white',
        'text_fg': 'black',
        'cursor': 'black',
        'select_bg': 'blue',}}

fonts = {
    'Arial':{'font': 'Arial 14 bold'},
    'Comic Sans MS':{'font': ('Comic Sans MS', 14, 'bold')},
    'Times New Roman':{'font': ('Times New Roman', 14, 'bold')},
}


text_fild = Text(f_text, bg='black',
                 fg='lime',
                 padx=10,
                 pady=10,
                 wrap=WORD,
                 insertbackground='lime',
                 selectbackground='lime',
                 spacing3=10,
                 width=0,
                 font='Arial 14 bold',
                 )
text_fild.pack(fill=BOTH, expand=1, side=LEFT)

scrollbar = Scrollbar(f_text, command=text_fild.yview)
scrollbar.pack(side=RIGHT, fill=Y)

text_fild.config(yscrollcommand=scrollbar.set)

root.mainloop()
