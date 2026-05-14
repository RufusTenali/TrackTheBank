from pathlib import Path

from PyQt5.QtCore import Qt
from PyQt5.QtGui import QIcon
from PyQt5.QtWidgets import QMainWindow, QTabWidget, QWidget, QVBoxLayout, QLabel

from pages.home_page import HomePage
from pages.spending_page import SpendingPage
from pages.goals_page import GoalsPage
from pages.insights_page import InsightsPage
from pages.progress_page import ProgressPage
from pages.notes_page import NotesPage
from styles.theme import STYLE_SHEET


class MainWindow(QMainWindow):
    """Main application window with tabbed navigation."""

    def __init__(self):
        super().__init__()
        self.setWindowTitle("TrackTheBank")
        self.setMinimumSize(1000, 700)
        self._setup_ui()

    def _setup_ui(self) -> None:
        self._apply_styles()
        self._tabs = QTabWidget()
        self._tabs.setTabPosition(QTabWidget.North)
        self._tabs.setMovable(False)

        self._tabs.addTab(HomePage(), "Home")
        self._tabs.addTab(SpendingPage(), "Spending")
        self._tabs.addTab(GoalsPage(), "Goals")
        self._tabs.addTab(ProgressPage(), "Progress")
        self._tabs.addTab(InsightsPage(), "Insights")
        self._tabs.addTab(NotesPage(), "Notes")

        self.setCentralWidget(self._tabs)
        self.statusBar().showMessage("Ready")

    def _apply_styles(self) -> None:
        self.setStyleSheet(STYLE_SHEET)
