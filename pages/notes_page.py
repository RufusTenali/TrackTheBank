from pathlib import Path

from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel, QTextEdit, QPushButton


class NotesPage(QWidget):
    """Simple notes page for tracking areas to be mindful of."""

    def __init__(self):
        super().__init__()
        self._note_path = Path("notes.txt")
        self._setup_ui()
        self._load_notes()

    def _setup_ui(self) -> None:
        layout = QVBoxLayout()
        title = QLabel("Notes")
        title.setObjectName("pageHeader")
        layout.addWidget(title)

        description = QLabel(
            "Use this section to capture quick notes, reminders, and ideas for staying on track."
        )
        description.setWordWrap(True)
        layout.addWidget(description)

        self._text_edit = QTextEdit()
        layout.addWidget(self._text_edit)

        save_button = QPushButton("Save notes")
        save_button.clicked.connect(self._save_notes)
        layout.addWidget(save_button)

        self.setLayout(layout)

    def _load_notes(self) -> None:
        if self._note_path.exists():
            self._text_edit.setPlainText(self._note_path.read_text(encoding="utf-8"))

    def _save_notes(self) -> None:
        self._note_path.write_text(self._text_edit.toPlainText(), encoding="utf-8")
