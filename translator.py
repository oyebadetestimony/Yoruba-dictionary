"""Translate words in English, Yoruba, Spanish, French, and German to English."""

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


if __name__ == "__main__":
    print("Translate a word to English (enter 'q' to quit).")
    print(f"Languages: {', '.join(LANGUAGES)}")

    while True:
        language = input("Enter the word's language: ").strip()
        if language.casefold() == "q":
            break
        if language.title() not in TRANSLATIONS_TO_ENGLISH:
            print(f"Unsupported language. Choose from: {', '.join(LANGUAGES)}")
            continue

        word = input("Enter a word: ").strip()
        if word.casefold() == "q":
            break
        translation = translate_to_english(word, language)

        if translation is None:
            print("Word not found in the dictionary.")
        else:
            print(f"English: {translation}")
