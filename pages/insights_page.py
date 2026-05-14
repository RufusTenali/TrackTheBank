from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel


class InsightsPage(QWidget):
    """Insights page for identifying spending opportunities."""

    def __init__(self):
        super().__init__()
        self._setup_ui()

    def _setup_ui(self) -> None:
        layout = QVBoxLayout()
        title = QLabel("Spending insights")
        title.setObjectName("pageHeader")
        layout.addWidget(title)

        description = QLabel(
            "This page will highlight areas of excessive spending and "
            "suggest where you can reduce costs to reach your goal faster."
        )
        description.setWordWrap(True)
        layout.addWidget(description)

        placeholder = QLabel("Insight cards and recommendations will appear here.")
        layout.addWidget(placeholder)

        self.setLayout(layout)
