# -*- coding: utf-8 -*-
"""
アプリ共通デザイントークン — v2 (2026 single-accent palette)

方針:
  ・アクセントカラーは primary blue 1色のみ
  ・破壊操作は red (danger) のみ
  ・それ以外は warm neutral (gray-50/200/500 系) で統一
  ・背景はハーシュな純白を避け F9FAFB (gray-50) を基調とする
"""
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QColor, QFont, QPalette
from PyQt6.QtWidgets import QApplication


def _system_uses_dark_mode() -> bool:
    app = QApplication.instance()
    return app is not None and app.styleHints().colorScheme() == Qt.ColorScheme.Dark


# The app imports this module after QApplication reads the system scheme.
_DARK_MODE = _system_uses_dark_mode()


def _color(light: str, dark: str) -> str:
    return dark if _DARK_MODE else light

# ── Primary accent ──────────────────────────────────────────────────
C_PRIMARY        = _color("#2563EB", "#315DD2")   # blue-600
C_PRIMARY_HOVER  = _color("#1D4ED8", "#254DBE")   # blue-700
C_PRIMARY_LIGHT  = _color("#EFF6FF", "#253858")   # blue-50  (背景・ハイライト用)
C_PRIMARY_BORDER = _color("#BFDBFE", "#4B6790")   # blue-200 (フォーカスリング・バナー枠)

# ── Danger ──────────────────────────────────────────────────────────
C_DANGER         = "#DC2626"   # red-600
C_DANGER_HOVER   = "#B91C1C"   # red-700

# ── Status (バッジ・状態表示専用。UIアクションには使わない) ──────────
C_SUCCESS        = "#16A34A"   # green-600
C_SUCCESS_HOVER  = "#15803D"   # green-700
C_SUCCESS_BG     = _color("#F0FDF4", "#17372C")   # green-50
C_SUCCESS_BORDER = _color("#86EFAC", "#42745D")   # green-300

C_WARNING        = "#D97706"   # amber-600 (通知バナー等)
C_WARNING_HOVER  = "#B45309"   # amber-700

# ── Neutral (アイコンの legacy マッピング含む) ────────────────────────
C_SECONDARY       = _color("#6B7280", "#606B7C")   # gray-500
C_SECONDARY_HOVER = _color("#4B5563", "#4B5563")   # gray-600

# 旧 Teal / Purple は Primary に統合 (import互換のためエイリアスを残す)
C_TEAL            = C_PRIMARY
C_TEAL_HOVER      = C_PRIMARY_HOVER
C_PURPLE          = C_PRIMARY
C_PURPLE_HOVER    = C_PRIMARY_HOVER

# ── Neutrals ────────────────────────────────────────────────────────
C_BG              = _color("#F9FAFB", "#191D24")   # gray-50  (app background)
C_BG_ALT          = _color("#F3F4F6", "#292F39")   # gray-100 (alternate rows)
C_SURFACE         = _color("#FFFFFF", "#222730")
C_BORDER          = _color("#E5E7EB", "#424A57")   # gray-200
C_BORDER_DARK     = _color("#D1D5DB", "#596475")   # gray-300

# ── Typography ──────────────────────────────────────────────────────
C_TEXT            = _color("#111827", "#EEF1F6")   # gray-900
C_TEXT_SUB        = _color("#6B7280", "#C3CCD9")   # gray-500
C_TEXT_MUTED      = _color("#9CA3AF", "#A1AEC1")   # gray-400
C_TEXT_LINK       = _color(C_PRIMARY, "#9ABEFF")
C_HIGHLIGHT       = _color("#DBEAFE", "#344F76")
C_INFO_TEXT       = _color("#1E40AF", "#BDD4FF")
C_SUCCESS_TEXT    = _color("#166534", "#A9E6BF")
C_WARN_BG         = _color("#FFFBEB", "#392E18")
C_WARN_BORDER     = _color("#FCD34D", "#806533")
C_WARN_TEXT       = _color("#92400E", "#F9D689")
C_REQUIRED_BG     = _color("#FFF0F3", "#472B3A")
C_INVALID_BG      = _color("#FFF59D", "#504019")


def apply_application_theme(app: QApplication) -> None:
    if not _DARK_MODE:
        return

    # Fusion uses the supplied palette for standard Qt controls and dialogs.
    app.setStyle("Fusion")
    palette = app.palette()
    role = QPalette.ColorRole
    for key, color in {
        role.Window: C_BG,
        role.WindowText: C_TEXT,
        role.Base: C_SURFACE,
        role.AlternateBase: C_BG_ALT,
        role.Text: C_TEXT,
        role.Button: C_BG_ALT,
        role.ButtonText: C_TEXT,
        role.PlaceholderText: C_TEXT_MUTED,
        role.Highlight: C_HIGHLIGHT,
        role.HighlightedText: C_TEXT,
        role.ToolTipBase: C_SURFACE,
        role.ToolTipText: C_TEXT,
        role.Link: C_TEXT_LINK,
        role.Light: C_BORDER_DARK,
        role.Midlight: C_BORDER,
        role.Mid: C_BORDER,
        role.Dark: C_BG,
        role.Shadow: C_BG,
    }.items():
        palette.setColor(key, QColor(color))
    for key in (role.WindowText, role.Text, role.ButtonText):
        palette.setColor(QPalette.ColorGroup.Disabled, key, QColor(C_TEXT_MUTED))
    app.setPalette(palette)

# ── Font ─────────────────────────────────────────────────────────────
FONT_FAMILY = "Meiryo UI"

def font_page_title() -> QFont:
    return QFont(FONT_FAMILY, 15, QFont.Weight.Bold)

def font_section_title() -> QFont:
    return QFont(FONT_FAMILY, 13, QFont.Weight.Bold)

def font_body() -> QFont:
    return QFont(FONT_FAMILY, 13)

# ── Spacing ──────────────────────────────────────────────────────────
PAGE_MARGIN     = (24, 20, 24, 20)
SECTION_SPACING = 16
FORM_SPACING    = 10

# ── Component sizes ──────────────────────────────────────────────────
BTN_H    = 36
BTN_H_SM = 28
INPUT_H  = 34
ROW_H    = 36

# ── Button styles ────────────────────────────────────────────────────
def _btn(bg: str, hover: str, text: str = "white") -> str:
    return (
        f"QPushButton {{ background: {bg}; color: {text}; border-radius: 5px; "
        f"border: none; font-size: 13px; font-family: '{FONT_FAMILY}'; "
        f"padding: 0 16px; }}"
        f"QPushButton:hover {{ background: {hover}; }}"
        f"QPushButton:disabled {{ background: {C_BG_ALT}; color: {C_TEXT_MUTED}; }}"
    )

BTN_PRIMARY   = _btn(C_PRIMARY,   C_PRIMARY_HOVER)
BTN_SUCCESS   = _btn(C_SUCCESS,   C_SUCCESS_HOVER)
BTN_DANGER    = _btn(C_DANGER,    C_DANGER_HOVER)
BTN_WARNING   = _btn(C_WARNING,   C_WARNING_HOVER)
BTN_SECONDARY = _btn(C_SECONDARY, C_SECONDARY_HOVER)
BTN_TEAL      = BTN_PRIMARY   # alias
BTN_PURPLE    = BTN_PRIMARY   # alias

# Ghost button（枠線あり・背景透明）
BTN_GHOST = (
    f"QPushButton {{ background: transparent; color: {C_TEXT_SUB}; "
    f"border: 1px solid {C_BORDER_DARK}; border-radius: 5px; "
    f"font-size: 13px; font-family: '{FONT_FAMILY}'; padding: 0 14px; }}"
    f"QPushButton:hover {{ background: {C_BG}; color: {C_TEXT}; "
    f"border-color: {C_BORDER_DARK}; }}"
    f"QPushButton:disabled {{ color: {C_TEXT_MUTED}; border-color: {C_BORDER}; }}"
)

# Outline button（白地・blue枠・blue文字）
BTN_OUTLINE = (
    f"QPushButton {{ background: {C_SURFACE}; color: {C_TEXT_LINK}; "
    f"border: 1px solid {C_TEXT_LINK}; border-radius: 5px; "
    f"font-size: 13px; font-family: '{FONT_FAMILY}'; padding: 0 16px; }}"
    f"QPushButton:hover {{ background: {C_PRIMARY_LIGHT}; }}"
    f"QPushButton:disabled {{ color: {C_TEXT_MUTED}; border-color: {C_BORDER_DARK}; }}"
)

# ── Input style ──────────────────────────────────────────────────────
INPUT_STYLE = (
    f"QLineEdit, QComboBox, QDateEdit, QSpinBox {{"
    f"  border: 1px solid {C_BORDER_DARK}; border-radius: 5px; "
    f"  padding: 2px 8px; font-size: 13px; font-family: '{FONT_FAMILY}'; "
    f"  background: {C_SURFACE}; color: {C_TEXT}; }}"
    f"QLineEdit:focus, QComboBox:focus, QDateEdit:focus {{"
    f"  border-color: {C_TEXT_LINK}; }}"
    f"QLineEdit:read-only {{ background: {C_BG}; color: {C_TEXT_SUB}; }}"
)

# ── Table style ──────────────────────────────────────────────────────
TABLE_STYLE = (
    f"QTableWidget {{"
    f"  border: 1px solid {C_BORDER}; border-radius: 6px; "
    f"  background: {C_SURFACE}; gridline-color: {C_BG_ALT}; "
    f"  font-size: 13px; font-family: '{FONT_FAMILY}'; }}"
    f"QTableWidget::item {{ padding: 4px 8px; color: {C_TEXT}; }}"
    f"QTableWidget::item:selected {{ background: {C_PRIMARY_LIGHT}; color: {C_TEXT}; }}"
    f"QTableWidget::item:hover {{ background: {C_HIGHLIGHT}; color: {C_TEXT}; }}"
    f"QTableWidget::item:alternate {{ background: {C_BG_ALT}; }}"
    f"QHeaderView::section {{"
    f"  background: {C_BG}; border: none; "
    f"  border-bottom: 2px solid {C_BORDER}; "
    f"  font-weight: bold; color: {C_TEXT_SUB}; "
    f"  font-size: 12px; font-family: '{FONT_FAMILY}'; padding: 6px 8px; }}"
    f"QTableWidget::indicator {{ width: 15px; height: 15px; }}"
    f"QTableWidget::indicator:unchecked {{"
    f"  border: 2px solid {C_BORDER_DARK}; border-radius: 3px; background: {C_SURFACE}; }}"
    f"QTableWidget::indicator:checked {{"
    f"  border: 2px solid {C_PRIMARY}; border-radius: 3px; background: {C_PRIMARY}; }}"
    f"QTableWidget::indicator:unchecked:hover {{ border-color: {C_TEXT_LINK}; }}"
)

# ── Labels ───────────────────────────────────────────────────────────
PAGE_TITLE_STYLE = f"color: {C_TEXT}; font-family: '{FONT_FAMILY}';"

FILTER_BAR_STYLE = (
    f"background: {C_SURFACE}; border: 1px solid {C_BORDER}; "
    f"border-radius: 6px; padding: 4px 0;"
)

CARD_STYLE = (
    f"background: {C_SURFACE}; border: 1px solid {C_BORDER}; border-radius: 8px;"
)

# ── Banner styles (info / warn) ───────────────────────────────────────
# 全モードバナーを統一：単一の neutral-blue info スタイル
INFO_BANNER = (
    f"background: {C_PRIMARY_LIGHT}; border: 1px solid {C_PRIMARY_BORDER}; "
    f"border-radius: 6px; padding: 6px 12px; "
    f"font-size: 11px; color: {C_INFO_TEXT}; font-family: '{FONT_FAMILY}';"
)

WARN_BANNER = (
    f"background: {C_WARN_BG}; border: 1px solid {C_WARN_BORDER}; "
    f"border-radius: 6px; padding: 6px 12px; "
    f"font-size: 11px; color: {C_WARN_TEXT}; font-family: '{FONT_FAMILY}';"
)

# ── Badge ────────────────────────────────────────────────────────────
def status_badge(color: str, bg: str) -> str:
    return (
        f"color: {color}; background: {bg}; border-radius: 3px; "
        f"padding: 2px 8px; font-size: 11px; font-weight: bold; "
        f"font-family: '{FONT_FAMILY}';"
    )

# ── Toolbar button styles (small padding) ────────────────────────────
BTN_TB_OUTLINE = (
    f"QPushButton {{ background: {C_SURFACE}; color: {C_TEXT_LINK}; "
    f"border: 1px solid {C_TEXT_LINK}; border-radius: 5px; "
    f"font-size: 12px; font-family: '{FONT_FAMILY}'; padding: 0 10px; }}"
    f"QPushButton:hover {{ background: {C_PRIMARY_LIGHT}; }}"
    f"QPushButton:disabled {{ color: {C_TEXT_MUTED}; border-color: {C_BORDER_DARK}; }}"
)

BTN_TB_DANGER = (
    f"QPushButton {{ background: {C_DANGER}; color: white; border-radius: 5px; "
    f"border: none; font-size: 12px; font-family: '{FONT_FAMILY}'; padding: 0 10px; }}"
    f"QPushButton:hover {{ background: {C_DANGER_HOVER}; }}"
)

# ── Segment button style ──────────────────────────────────────────────
def seg_btn_style(pos: str) -> str:
    """pos: 'left' | 'mid' | 'right'"""
    r_tl = "4px" if pos == "left"  else "0px"
    r_tr = "4px" if pos == "right" else "0px"
    r_bl = "4px" if pos == "left"  else "0px"
    r_br = "4px" if pos == "right" else "0px"
    border_right = "none" if pos != "right" else f"1px solid {C_BORDER_DARK}"
    return (
        f"QPushButton {{"
        f"  background: {C_SURFACE}; color: {C_TEXT_LINK};"
        f"  border-top: 1px solid {C_BORDER_DARK};"
        f"  border-bottom: 1px solid {C_BORDER_DARK};"
        f"  border-left: 1px solid {C_BORDER_DARK};"
        f"  border-right: {border_right};"
        f"  border-top-left-radius: {r_tl}; border-bottom-left-radius: {r_bl};"
        f"  border-top-right-radius: {r_tr}; border-bottom-right-radius: {r_br};"
        f"  font-size: 12px; font-family: '{FONT_FAMILY}'; padding: 0 12px; }}"
        f"QPushButton:checked {{"
        f"  background: {C_PRIMARY}; color: white;"
        f"  border-color: {C_PRIMARY}; }}"
        f"QPushButton:hover:!checked {{ background: {C_PRIMARY_LIGHT}; }}"
    )

# ── Step indicator styles ─────────────────────────────────────────────
STEP_STYLES: dict[str, str] = {
    "done": (
        f"background: {C_SUCCESS_BG}; color: {C_SUCCESS_TEXT}; border-radius: 5px;"
        f"font-size: 12px; font-family: '{FONT_FAMILY}'; padding: 0 10px;"
    ),
    "active": (
        f"background: {C_PRIMARY}; color: white; border-radius: 5px;"
        f"font-size: 12px; font-weight: bold; font-family: '{FONT_FAMILY}'; padding: 0 10px;"
    ),
    "pending": (
        f"background: {C_BG_ALT}; color: {C_TEXT_MUTED}; border-radius: 5px;"
        f"font-size: 12px; font-family: '{FONT_FAMILY}'; padding: 0 10px;"
    ),
}

# ── Radio button (legacy) ─────────────────────────────────────────────
MODE_RADIO_STYLE = (
    f"QRadioButton {{"
    f"  font-size: 12px; font-family: '{FONT_FAMILY}'; spacing: 6px; }}"
    f"QRadioButton::indicator {{"
    f"  width: 14px; height: 14px; border-radius: 7px; "
    f"  border: 2px solid {C_BORDER_DARK}; background: {C_SURFACE}; }}"
    f"QRadioButton::indicator:checked {{"
    f"  background: {C_PRIMARY}; border-color: {C_TEXT_LINK}; }}"
    f"QRadioButton::indicator:hover {{ border-color: {C_TEXT_LINK}; }}"
)
