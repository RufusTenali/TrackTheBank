from pathlib import Path

import pandas as pd
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QIcon
from PyQt5.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QPushButton,
    QFileDialog,
    QLabel,
    QTableWidget,
    QTableWidgetItem,
    QHBoxLayout,
)

from services.data_loader import load_transaction_file


class HomePage(QWidget):
    """Home page for file selection and spending preview."""

    def __init__(self):
        super().__init__()
        self._data_frame = pd.DataFrame()
        self._setup_ui()

    def _setup_ui(self) -> None:
        layout = QVBoxLayout()

        header = QLabel("Import your Excel or CSV spending file")
        header.setObjectName("pageHeader")
        layout.addWidget(header)

        button_row = QHBoxLayout()
        self._import_button = QPushButton("Select File")
        self._import_button.clicked.connect(self._on_select_file)
        button_row.addWidget(self._import_button)

        self._file_label = QLabel("No file selected")
        button_row.addWidget(self._file_label)
        layout.addLayout(button_row)

        self._preview_label = QLabel("Preview your imported transactions below.")
        layout.addWidget(self._preview_label)

        self._table = QTableWidget()
        layout.addWidget(self._table)

        self.setLayout(layout)

    def _on_select_file(self) -> None:
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Open transaction file",
            str(Path.home()),
            "Excel and CSV files (*.xlsx *.xls *.csv)",
        )
        if not file_path:
            return

        self._file_label.setText(f"Loaded: {Path(file_path).name}")
        self._data_frame = load_transaction_file(file_path)
        self._update_preview()

    def _update_preview(self) -> None:
        if self._data_frame.empty:
            self._preview_label.setText("No transactions loaded.")
            self._table.clear()
            self._table.setRowCount(0)
            self._table.setColumnCount(0)
            return

        self._preview_label.setText("Imported transactions preview")
        self._table.setColumnCount(len(self._data_frame.columns))
        self._table.setHorizontalHeaderLabels(self._data_frame.columns.tolist())
        self._table.setRowCount(min(15, len(self._data_frame)))

        for row_index, (_, row) in enumerate(self._data_frame.head(15).iterrows()):
            for col_index, value in enumerate(row.tolist()):
                item = QTableWidgetItem(str(value))
                item.setFlags(Qt.ItemIsSelectable | Qt.ItemIsEnabled)
                self._table.setItem(row_index, col_index, item)
