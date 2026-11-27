import os

# MiniSBD avoids Stanza's on-demand model download, keeping translation fully offline
os.environ.setdefault("ARGOS_STANZA_AVAILABLE", "0")
os.environ.setdefault("ARGOS_CHUNK_TYPE", "MINISBD")

from tkinter import *
import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
import argostranslate.package
import argostranslate.translate

LANGUAGE_CODES = {
    "Persian": "fa",
    "English": "en",
    "Swedish": "sv",
}

# Creating Tkinter window
root = tk.Tk()
root.attributes('-topmost', True)
root.title("Argos Translate Emulator v1.0")
# root.iconbitmap('./google_translate_icon.ico')
root.resizable(False, False)
# root.geometry("530x330")
# root.maxsize(530, 330)
# root.minsize(530, 330)


def ensure_language_pair_installed(from_code, to_code):
    installed_languages = argostranslate.translate.get_installed_languages()
    from_lang = next((lang for lang in installed_languages if lang.code == from_code), None)
    if from_lang and from_lang.get_translation(
        next((lang for lang in installed_languages if lang.code == to_code), None)
    ):
        return

    argostranslate.package.update_package_index()
    available_packages = argostranslate.package.get_available_packages()
    package = next(
        (p for p in available_packages if p.from_code == from_code and p.to_code == to_code),
        None,
    )
    if package is None:
        raise ValueError(f"No offline language package available for {from_code} -> {to_code}")
    argostranslate.package.install_from_path(package.download())


def translate():
    language_1 = t1.get("1.0", "end-1c")
    from_code = LANGUAGE_CODES[auto_detect_language.get()]
    to_code = LANGUAGE_CODES[choose_langauge.get()]

    if language_1 == "":
        messagebox.showerror("!خطا", "!حداقل یه چیزی تو باکس سمت چپ بنویس")
    else:
        t2.delete(1.0, "end")
        try:
            ensure_language_pair_installed(from_code, to_code)
            output = argostranslate.translate.translate(language_1, from_code, to_code)
            t2.insert("end", output)
        except Exception as e:
            messagebox.showerror("Translation Error", f"Failed to translate: {e}")


# function to clear the input fields
def clear():
    t1.delete(1.0, "end")
    t2.delete(1.0, "end")
    messagebox.showinfo("!توجه", "!تمیزتر از کون ملا👌")


# selectBox 1 for the source language (argos-translate needs an explicit source, no auto-detect)
auto_detect_language = tk.StringVar()

auto_detect = ttk.Combobox(
    root,
    width=20,
    textvariable=auto_detect_language,
    state="readonly",
    font=("verdana", 10, "bold"),
)

auto_detect["values"] = (
    "Persian",
    "English",
    "Swedish"
    )

auto_detect.current(1)

# selectBox 2 for selected language
language_selected = tk.StringVar()
choose_langauge = ttk.Combobox(
    root,
    width=20,
    textvariable=language_selected,
    state="readonly",
    font=("verdana", 10, "bold"),
)

# list of available language options for translation
choose_langauge["values"] = (
    "Persian",
    "English",
    "Swedish"
    )

choose_langauge.current(0)

# to store Input Text
t1 = Text(root, width=30, height=10, background='light yellow', relief=GROOVE, wrap='word')

# To store translated Text
t2 = Text(root, width=30, height=10, background='ivory2', relief=GROOVE, wrap='word')

btn_translate = Button(
    root,
    text="Translate",
    relief=RAISED,
    # borderwidth=3,
    font=("verdana", 10, "bold"),
    cursor="hand2",
    foreground="Green",
    command=translate,
    width=10,
    background='honeydew2',
    activebackground='gold'
)

btn_clear = Button(
    root,
    text="Clear",
    relief=RAISED,
    # borderwidth=3,
    font=("verdana", 10, "bold"),
    cursor="hand2",
    foreground="Red",
    command=clear,
    width=10,
    background='honeydew2',
    activebackground='light salmon'
)

lbl_contact = Label(text='Contact me via @amirmsntele2 on Telegram!')

auto_detect.grid(row=0, column=0, pady=10)
choose_langauge.grid(row=0, column=2, pady=10)
t1.grid(row=1, column=0, padx=5, pady=5)
t2.grid(row=1, column=2, padx=5, pady=5)
btn_translate.grid(row=1, column=1, sticky='n', padx=5, pady=5)
btn_clear.grid(row=1, column=1, sticky='s', padx=5, pady=5)
lbl_contact.grid(row=3, column=0, columnspan=3, sticky='ew', pady=10)

root.mainloop()
