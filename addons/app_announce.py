"""ينطق اسم التطبيق لما تتغير الشاشة لتطبيق مختلف."""
import rawi

_last = {"pkg": ""}


def on_event(event):
    if event.type != rawi.TYPE_WINDOW_STATE_CHANGED:
        return
    pkg = event.package or ""
    if not pkg or pkg == _last["pkg"]:
        return
    _last["pkg"] = pkg
    name = pkg.split(".")[-1]
    if name and name not in ("android", "systemui"):
        rawi.speak(name, interrupt=False)
