import asyncio
import time
import re
from googletrans import Translator, LANGUAGES

translator = Translator()

def CodeLang(lang):
    lang = lang.lower()
    
    # якщо це код мови
    if lang in LANGUAGES:
        return LANGUAGES[lang]
    
    # якщо це назва мови
    for code in LANGUAGES:
        if LANGUAGES[code].lower() == lang:
            return code
    
    return "Помилка"

def LangDetect(txt):
    try:
        result = translator.detect(txt)
        return result.lang, result.confidence
    except:
        return "error", 0

def TransLate(text, lang):
    try:
        # якщо ввели назву мови → переводимо в код
        if lang.lower() not in LANGUAGES:
            lang = CodeLang(lang)
        
        if lang == "Помилка":
            return "Помилка перекладу"
        
        result = translator.translate(text, dest=lang)
        return result.text
    except:
        return "Помилка перекладу"

async def async_translate(sentence, lang):
    # просто асинхронна функція без потоків
    return TransLate(sentence, lang)

async def main():
    filename = "steve_jobs.txt"
    target_lang = "pt"

    print("-" * 40)

    try:
        file = open(filename, "r", encoding="utf-8")
        text = file.read()
        file.close()
    except:
        print("Файл не знайдено")
        return

    print("Файл:", filename)

    char_count = len(text)
    sentences = re.split(r'[.!?]', text)
    TxtList = [s.strip() for s in sentences if s.strip()]

    print("К-сть символів:", char_count)
    print("К-сть речень:", len(TxtList))

    lang, conf = LangDetect(text)
    print("Мова:", lang, "confidence:", conf)

    print("\nОригінал:\n", text)

    print("\n--- Синхронний переклад ---")
    start = time.time()

    translated = []
    for s in TxtList:
        translated.append(TransLate(s, target_lang))

    end = time.time()

    print("Переклад:\n", " ".join(translated))
    print("Час:", round(end - start, 4), "сек")

    print("\n--- Асинхронний переклад ---")
    start = time.time()

    tasks = []
    for s in TxtList:
        tasks.append(async_translate(s, target_lang))

    result = await asyncio.gather(*tasks)

    end = time.time()

    print("Переклад:\n", " ".join(result))
    print("Час:", round(end - start, 4), "сек")


if __name__ == "__main__":
    asyncio.run(main())