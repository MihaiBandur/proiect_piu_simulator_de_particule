# spatieri, multipli de 4
SPACING_BASE = 4
SPACING_XS = SPACING_BASE
SPACING_S = SPACING_BASE * 2
SPACING_M = SPACING_BASE * 4

CORNER_RADIUS = 6

FONT_SIZE_MIN = 10
FONT_SIZE_BASE = 10
FONT_SIZE_GATE = 11

FONT_SCALES = [
    ("Normal", 1.0),
    ("Mare", 1.25),
    ("Foarte mare", 1.5),
]

PALETTE_NORMAL = {
    "primary": "#2a6fdb",
    "primary_text": "#ffffff",
    "gate_single": "#2f74c8",
    "gate_controlled": "#17806d",
    "gate_measure": "#666e79",
    "gate_text": "#ffffff",
    "gate_controlled_text": "#ffffff",
    "invalid": "#d64545",
    "highlight": "#f2b134",
}

# culori Okabe-Ito
PALETTE_COLORBLIND = {
    "primary": "#0072b2",
    "primary_text": "#ffffff",
    "gate_single": "#0072b2",
    "gate_controlled": "#e69f00",
    "gate_measure": "#555555",
    "gate_text": "#ffffff",
    "gate_controlled_text": "#000000",
    "invalid": "#d55e00",
    "highlight": "#f0e442",
}

GATE_HOVER_LIGHTER = 120
GATE_PRESSED_DARKER = 120

GATE_PADDING = SPACING_S
GATE_CONTROLLED_WIDTH_FACTOR = 2

STATISTICS_MIN_HEIGHT = 180
CIRCUIT_MIN_WIDTH = 400
CIRCUIT_MIN_HEIGHT = 200

CIRCUIT_STRETCH = 2
STATISTICS_STRETCH = 1

_colorblindMode = False
_fontScale = 1.0


def color(name):
    palette = PALETTE_COLORBLIND if _colorblindMode else PALETTE_NORMAL
    return palette[name]


def setColorblindMode(enabled):
    global _colorblindMode
    _colorblindMode = bool(enabled)


def fontScale():
    return _fontScale


def setFontScale(scale):
    global _fontScale
    _fontScale = scale


def fontPointSize(baseSize=FONT_SIZE_BASE):
    return max(FONT_SIZE_MIN, round(baseSize * _fontScale))


def primaryButtonQss():
    return (
        f"QToolButton {{ background-color: {color('primary')}; color: {color('primary_text')};"
        f" font-weight: bold; border-radius: {CORNER_RADIUS}px;"
        f" padding: {SPACING_XS}px {SPACING_M}px; }}"
    )


# zona de circuit
from PySide6.QtCore import Qt
from PySide6.QtGui import QColor, QPen

CIRCUIT_MIN_COLUMNS = 8  # pasi vizibili minim
CIRCUIT_TRAILING_COLUMNS = 2  # pasi liberi la final
CIRCUIT_WIRE_WIDTH = 2
CIRCUIT_CONTROL_LINE_WIDTH = 3
CIRCUIT_GRID_WIDTH = 1
CIRCUIT_CURSOR_WIDTH = 2
CIRCUIT_PREVIEW_OPACITY = 0.55  # poarta fantoma
CIRCUIT_INVALID_OPACITY = 0.30
CIRCUIT_HOVER_OPACITY = 0.10
CIRCUIT_CONTROL_RADIUS_FACTOR = 0.14
CIRCUIT_TARGET_RADIUS_FACTOR = 0.32
CIRCUIT_CLASSICAL_WIDTH = 1
CIRCUIT_CLASSICAL_GAP = 4
CIRCUIT_REJECTED_WIDTH = 2
CIRCUIT_REJECTED_MS = 1500  # milisecunde

# simbolul de masurare
CIRCUIT_METER_ARC_FACTOR = 0.30
CIRCUIT_METER_BASELINE_FACTOR = 0.14
CIRCUIT_METER_NEEDLE_FACTOR = 0.40
CIRCUIT_METER_NEEDLE_ANGLE = 50  # grade
CIRCUIT_METER_LINE_FACTOR = 0.065
CIRCUIT_ANCILLA_GAP = 1  # px

CIRCUIT_COLORS_NORMAL = {
    "wire": "#8a9099",
    "grid": "#e3e6ea",
    "cursor": "#2a6fdb",
}

CIRCUIT_COLORS_COLORBLIND = {
    "wire": "#555555",
    "grid": "#d9dce0",
    "cursor": "#0072b2",
}


def circuitColor(name):
    palette = CIRCUIT_COLORS_COLORBLIND if _colorblindMode else CIRCUIT_COLORS_NORMAL
    return palette[name]


def wirePen():
    return QPen(QColor(circuitColor("wire")), CIRCUIT_WIRE_WIDTH)


def gridPen():
    return QPen(QColor(circuitColor("grid")), CIRCUIT_GRID_WIDTH)


def cursorPen():
    return QPen(QColor(circuitColor("cursor")), CIRCUIT_CURSOR_WIDTH, Qt.PenStyle.DashLine)


def classicalWirePen():
    return QPen(QColor(circuitColor("wire")), CIRCUIT_CLASSICAL_WIDTH)


def rejectedPen():
    pen = QPen(QColor(color("invalid")), CIRCUIT_REJECTED_WIDTH)
    pen.setJoinStyle(Qt.PenJoinStyle.RoundJoin)
    return pen


def meterPen(colorName, gateSide):
    pen = QPen(QColor(color(colorName)), max(1.0, gateSide * CIRCUIT_METER_LINE_FACTOR))
    pen.setCapStyle(Qt.PenCapStyle.RoundCap)
    return pen

# histograma si tabelul
HISTOGRAM_TICK_COUNT = 4
HISTOGRAM_BAR_FILL = 0.7
HISTOGRAM_MAX_BAR_WIDTH = 48
HISTOGRAM_MIN_PLOT_HEIGHT = 80
HISTOGRAM_LINE_WIDTH = 1

RESULTS_COLORS_NORMAL = {
    "bar": "#4a90e2",
    "grid": "#e3e6ea",
    "axis": "#8a9099",
}

RESULTS_COLORS_COLORBLIND = {
    "bar": "#0072b2",
    "grid": "#d9dce0",
    "axis": "#555555",
}


def resultsColor(name):
    palette = RESULTS_COLORS_COLORBLIND if _colorblindMode else RESULTS_COLORS_NORMAL
    return palette[name]


def histogramGridPen():
    return QPen(QColor(resultsColor("grid")), HISTOGRAM_LINE_WIDTH)


def histogramAxisPen():
    return QPen(QColor(resultsColor("axis")), HISTOGRAM_LINE_WIDTH)
