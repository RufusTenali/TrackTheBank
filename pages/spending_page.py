from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel


class SpendingPage(QWidget):
    """Spending overview page with grouped category summaries."""

    def __init__(self):
        super().__init__()
        self._setup_ui()

    def _setup_ui(self) -> None:
        layout = QVBoxLayout()
        title = QLabel("Spending overview")
        title.setObjectName("pageHeader")
        layout.addWidget(title)

        description = QLabel(
            "This screen will display month-by-month spending by category, "
            "with color-coded totals and charts for easier review."
        )
        description.setWordWrap(True)
        layout.addWidget(description)

        placeholder = QLabel("Category summary and chart view will be shown here.")
        layout.addWidget(placeholder)

        self.setLayout(layout)
