import os
import tkinter as tk
from tkinter import filedialog, messagebox, ttk

def find_log_files(dirs):
    files_to_delete = []
    for base_dir in dirs:
        for root, dirs, files in os.walk(base_dir):
            if os.path.basename(root) == 'Log':
                for file in files:
                    full_path = os.path.join(root, file)
                    files_to_delete.append(full_path)
    return files_to_delete

def delete_files(files):
    skipped = []
    deleted = []
    for fpath in files:
        try:
            os.remove(fpath)
            deleted.append(fpath)
        except (PermissionError, OSError):
            skipped.append(fpath)
    return deleted, skipped

def show_files_list(files):
    win = tk.Toplevel()
    win.title("Файлы для удаления")
    win.geometry("700x400")
    win.minsize(400, 200)

    # Используем grid для управления расположением
    win.grid_rowconfigure(0, weight=1)   # Текст с прокруткой растягивается
    win.grid_columnconfigure(0, weight=1)

    # Текст и скроллбар
    text = tk.Text(win, wrap=tk.NONE, borderwidth=2, relief='sunken')
    text.grid(row=0, column=0, sticky='nsew', padx=(10,0), pady=10)

    scrollbar = ttk.Scrollbar(win, orient="vertical", command=text.yview)
    scrollbar.grid(row=0, column=1, sticky='ns', pady=10, padx=(0,10))

    text.config(yscrollcommand=scrollbar.set)

    # Заполняем текст файлами
    for file in files:
        text.insert(tk.END, file + "\n")

    # Панель кнопок внизу
    btn_frame = tk.Frame(win, relief='raised', borderwidth=1)
    btn_frame.grid(row=1, column=0, columnspan=2, sticky='ew')
    btn_frame.grid_columnconfigure(0, weight=1)
    btn_frame.grid_columnconfigure(1, weight=1)

    def on_confirm():
        win.confirmed = True
        win.destroy()

    def on_cancel():
        win.confirmed = False
        win.destroy()

    btn_yes = ttk.Button(btn_frame, text="Удалить", command=on_confirm)
    btn_yes.grid(row=0, column=0, sticky='ew', padx=10, pady=5)

    btn_no = ttk.Button(btn_frame, text="Отмена", command=on_cancel)
    btn_no.grid(row=0, column=1, sticky='ew', padx=10, pady=5)

    win.confirmed = False
    win.grab_set()
    win.wait_window()
    return win.confirmed

def main():
    root = tk.Tk()
    root.withdraw()

    messagebox.showinfo("Инструкция", "Выберите папки для обработки. Для выбора нескольких папок, выбирайте их по очереди.")

    selected_dirs = []
    while True:
        folder = filedialog.askdirectory(title="Выберите папку для обработки (Отмена для завершения)")
        if not folder:
            break
        selected_dirs.append(folder)
        if not messagebox.askyesno('Продолжить', 'Вы хотите выбрать еще папки?'):
            break

    if not selected_dirs:
        messagebox.showinfo("Информация", "Папки для обработки не выбраны. Выход.")
        return

    files_to_delete = find_log_files(selected_dirs)
    if not files_to_delete:
        messagebox.showinfo("Информация", "Файлы для удаления в папках Log не найдены.")
        return

    if not show_files_list(files_to_delete):
        messagebox.showinfo("Отмена", "Удаление отменено.")
        return

    deleted, skipped = delete_files(files_to_delete)
    msg = f"Удалено файлов: {len(deleted)}"
    if skipped:
        msg += f"\nНе удалось удалить файлов (заняты или ошибка): {len(skipped)}"
    messagebox.showinfo("Результат", msg)

if __name__ == '__main__':
    main()
