"""نغمة صغيرة مع كل تفعيل عنصر، حتى لو ما عيّنتش مؤثر من شاشة المؤثرات."""
import rawi


def on_event(event):
    if event.type == rawi.TYPE_VIEW_CLICKED:
        rawi.beep(1150, 40)
