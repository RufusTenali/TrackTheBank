from PyQt5.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel,
    QFormLayout,
    QLineEdit,
    QPushButton,
    QHBoxLayout,
)

from services.goals import calculate_monthly_savings


class GoalsPage(QWidget):
    """Goal planning page for savings and monthly targets."""

    def __init__(self):
        super().__init__()
        self._setup_ui()

    def _setup_ui(self) -> None:
        layout = QVBoxLayout()
        title = QLabel("Savings goal calculator")
        title.setObjectName("pageHeader")
        layout.addWidget(title)

        form = QFormLayout()
        self._target_input = QLineEdit()
        self._months_input = QLineEdit()
        self._current_input = QLineEdit()

        form.addRow("Target amount (e.g. 5000)", self._target_input)
        form.addRow("Plan months (e.g. 6)", self._months_input)
        form.addRow("Current savings (optional)", self._current_input)
        layout.addLayout(form)

        button_row = QHBoxLayout()
        self._calculate_button = QPushButton("Calculate")
        self._calculate_button.clicked.connect(self._calculate_goal)
        button_row.addWidget(self._calculate_button)
        layout.addLayout(button_row)

        self._result_label = QLabel("Enter your goal and time horizon, then click Calculate.")
        self._result_label.setWordWrap(True)
        layout.addWidget(self._result_label)

        self.setLayout(layout)

    def _calculate_goal(self) -> None:
        target = self._target_input.text().strip()
        months = self._months_input.text().strip()
        current = self._current_input.text().strip() or "0"

        if not target or not months:
            self._result_label.setText("Please enter both a target amount and a number of months.")
            return

        monthly, total = calculate_monthly_savings(target, months, current)
        self._result_label.setText(
            f"Monthly savings needed: {monthly:.2f}\n"
            f"Savings remaining: {total:.2f} over {months} months."
        )
