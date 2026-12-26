"""تقصير الروابط: بدل ما القارئ يقرأ رابط طويل حرف حرف، يقول "رابط"."""
import rawi

import re

URL = re.compile(r"(https?://|www\.)\S+", re.IGNORECASE)


def on_speak(text):
    if not URL.search(text):
        return None          # ما فيش رابط، سيب الكلام زي ما هو
    return URL.sub("رابط", text)
