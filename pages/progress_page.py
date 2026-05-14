from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel, QProgressBar


class ProgressPage(QWidget):
    """Progress page for goal completion tracking."""

    def __init__(self):
        super().__init__()
        self._setup_ui()

    def _setup_ui(self) -> None:
        layout = QVBoxLayout()
        title = QLabel("Goal progress")
        title.setObjectName("pageHeader")
        layout.addWidget(title)

        self._progress_bar = QProgressBar()
        self._progress_bar.setValue(0)
        layout.addWidget(self._progress_bar)

        self._status_label = QLabel(
            "Progress toward your target will be shown here after you set a goal."
        )
        self._status_label.setWordWrap(True)
        layout.addWidget(self._status_label)

        self.setLayout(layout)
