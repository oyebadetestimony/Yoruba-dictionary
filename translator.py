"""Translate words in English, Yoruba, Spanish, French, and German to English."""

import tkinter as tk
from tkinter import ttk

WORD_TRANSLATIONS = {
    "hello": {
        "English": "hello",
        "Yoruba": "ẹ n lẹ",
        "Spanish": "hola",
        "French": "bonjour",
        "German": "hallo",
    },
    "goodbye": {
        "English": "goodbye",
        "Yoruba": "ó dàbọ̀",
        "Spanish": "adiós",
        "French": "au revoir",
        "German": "auf wiedersehen",
    },
    "please": {
        "English": "please",
        "Yoruba": "jọ̀wọ́",
        "Spanish": "por favor",
        "French": "s'il vous plaît",
        "German": "bitte",
    },
    "thank you": {
        "English": "thank you",
        "Yoruba": "ẹ ṣé",
        "Spanish": "gracias",
        "French": "merci",
        "German": "danke",
    },
    "yes": {
        "English": "yes",
        "Yoruba": "bẹ́ẹ̀ ni",
        "Spanish": "sí",
        "French": "oui",
        "German": "ja",
    },
    "no": {
        "English": "no",
        "Yoruba": "rárá",
        "Spanish": "no",
        "French": "non",
        "German": "nein",
    },
    "water": {
        "English": "water",
        "Yoruba": "omi",
        "Spanish": "agua",
        "French": "eau",
        "German": "wasser",
    },
    "food": {
        "English": "food",
        "Yoruba": "oúnjẹ",
        "Spanish": "comida",
        "French": "nourriture",
        "German": "essen",
    },
    "house": {
        "English": "house",
        "Yoruba": "ilé",
        "Spanish": "casa",
        "French": "maison",
        "German": "haus",
    },
    "book": {
        "English": "book",
        "Yoruba": "ìwé",
        "Spanish": "libro",
        "French": "livre",
        "German": "buch",
    },
    "friend": {
        "English": "friend",
        "Yoruba": "ọ̀rẹ́",
        "Spanish": "amigo",
        "French": "ami",
        "German": "freund",
    },
    "family": {
        "English": "family",
        "Yoruba": "ẹbí",
        "Spanish": "familia",
        "French": "famille",
        "German": "familie",
    },
    "school": {
        "English": "school",
        "Yoruba": "ilé-ẹ̀kọ́",
        "Spanish": "escuela",
        "French": "école",
        "German": "schule",
    },
    "sun": {
        "English": "sun",
        "Yoruba": "òrùn",
        "Spanish": "sol",
        "French": "soleil",
        "German": "sonne",
    },
    "moon": {
        "English": "moon",
        "Yoruba": "òsùpá",
        "Spanish": "luna",
        "French": "lune",
        "German": "mond",
    },
    "dog": {
        "English": "dog",
        "Yoruba": "ajá",
        "Spanish": "perro",
        "French": "chien",
        "German": "hund",
    },
    "cat": {
        "English": "cat",
        "Yoruba": "ológbò",
        "Spanish": "gato",
        "French": "chat",
        "German": "katze",
    },
    "apple": {
        "English": "apple",
        "Yoruba": "apụ́ù",
        "Spanish": "manzana",
        "French": "pomme",
        "German": "apfel",
    },
    "bread": {
        "English": "bread",
        "Yoruba": "búrẹ́dì",
        "Spanish": "pan",
        "French": "pain",
        "German": "brot",
    },
    "milk": {
        "English": "milk",
        "Yoruba": "wàrà",
        "Spanish": "leche",
        "French": "lait",
        "German": "milch",
    },
}

LANGUAGES = ("English", "Yoruba", "Spanish", "French", "German")
TRANSLATIONS_TO_ENGLISH = {
    language: {
        translations[language].casefold(): english
        for english, translations in WORD_TRANSLATIONS.items()
    }
    for language in LANGUAGES
}


def translate_to_english(word, language):
    """Return a word's English equivalent, or None if it is not in the dictionary."""
    language = language.strip().title()
    if language not in TRANSLATIONS_TO_ENGLISH:
        raise ValueError(f"Unsupported language: {language}")
    return TRANSLATIONS_TO_ENGLISH[language].get(word.strip().casefold())


def create_app(root):
    """Build the translator window."""
    root.title("NAIJA TRANSLATION")
    root.resizable(False, False)

    content = ttk.Frame(root, padding=20)
    content.grid()

    ttk.Label(content, text="Select a language:").grid(
        row=0, column=0, sticky="w", pady=(0, 6)
    )
    selected_language = tk.StringVar(value=LANGUAGES[0])
    language_menu = ttk.Combobox(
        content,
        textvariable=selected_language,
        values=LANGUAGES,
        state="readonly",
        width=28,
    )
    language_menu.grid(row=1, column=0, sticky="ew", pady=(0, 14))

    ttk.Label(content, text="Enter a word:").grid(
        row=2, column=0, sticky="w", pady=(0, 6)
    )
    word_input = ttk.Entry(content, width=32)
    word_input.grid(row=3, column=0, sticky="ew", pady=(0, 14))

    translated_word = tk.StringVar(value="Translated word: ")
    result_label = ttk.Label(
        content, textvariable=translated_word, wraplength=280
    )
    result_label.grid(row=4, column=0, sticky="w", pady=(0, 14))

    def translate():
        word = word_input.get()
        language = selected_language.get()
        result = translate_to_english(word, language)
        if result is None:
            translated_word.set("Translated word: Word not found.")
        else:
            translated_word.set(f"Translated word: {result}")

    translate_button = ttk.Button(content, text="Translate", command=translate)
    translate_button.grid(row=5, column=0, sticky="ew")
    word_input.focus()


if __name__ == "__main__":
    window = tk.Tk()
    create_app(window)
    window.mainloop()
