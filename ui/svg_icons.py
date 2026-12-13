from pathlib import Path

from PySide6.QtGui import QIcon

ICONS_DIR = Path(__file__).with_name("icons")


def icon(name):
    return QIcon(str(ICONS_DIR / f"{name}.svg"))
