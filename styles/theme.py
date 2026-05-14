from styles.colors import BACKGROUND, PRIMARY, SECONDARY, ACCENT, TEXT, CARD, BORDER

STYLE_SHEET = f"""
QWidget {{
    background-color: {BACKGROUND};
    color: {TEXT};
    font-family: Arial, sans-serif;
    font-size: 13px;
}}

QMainWindow {{
    background-color: {BACKGROUND};
}}

QTabWidget::pane {{
    border: 1px solid {BORDER};
    background: {CARD};
}}

QTabBar::tab {{
    background: {SECONDARY};
    color: white;
    padding: 10px 16px;
    border-radius: 8px 8px 0 0;
    margin-right: 2px;
}}

QTabBar::tab:selected {{
    background: {PRIMARY};
}}

QPushButton {{
    background-color: {ACCENT};
    color: white;
    border: none;
    border-radius: 6px;
    padding: 10px 16px;
}}

QPushButton:hover {{
    background-color: #e59347;
}}

QLineEdit, QTextEdit, QTableWidget {{
    background-color: white;
    border: 1px solid {BORDER};
    border-radius: 6px;
    padding: 8px;
}}

#pageHeader {{
    font-size: 22px;
    font-weight: bold;
    margin-bottom: 8px;
}}
"""
