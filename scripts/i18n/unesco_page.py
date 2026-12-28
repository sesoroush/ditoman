"""iran-unesco.<lang>.html: what the text translators do not reach (28 Dec 2026): the credit that the page script shows when a
small photo is tapped, numbers of the table with the decimal sign of the language, and one kind of digits on the Arabic page."""
import re

PHOTO = {"tr": "Fotoğraf: ", "ru": "Фото: ", "zh": "照片：", "pt": "Foto: ", "es": "Foto: ", "fr": "Photo : ", "de": "Foto: ", "ar": "الصورة: "}
DIGITS = str.maketrans("۰۱۲۳۴۵۶۷۸۹٠١٢٣٤٥٦٧٨٩٫", "01234567890123456789.")


def finish(s, lang):
    s = s.replace('data-credit="Photo: ', f'data-credit="{PHOTO[lang]}')
    if lang == "ar":
        s = re.sub(r'(<div class="un-credit"[^>]*>(?:\s*<[^>]+>)*\s*)Photo: ', lambda m: m[1] + PHOTO["ar"], s)
        a, tag, b = s.partition("<main")
        return a + tag + re.sub(r">[^<]+<", lambda m: m[0].translate(DIGITS), b)
    if lang != "zh":   # 1,412.9 -> 1.412,9
        s = re.sub(r"(<td>(?:<[^>]+>)*)([\d,]+\.\d)(?=<)", lambda m: m[1] + m[2].replace(",", "\u00a0" if lang in ("ru", "fr") else "@").replace(".", ",").replace("@", "."), s)
    return s
