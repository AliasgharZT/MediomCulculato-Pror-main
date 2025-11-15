
import sys
from PySide6.QtWidgets import QApplication
from front import CalculatorUI
from backend import CalculatorBackend

class CalculatorApp:
    def __init__(self):
        self.app = QApplication(sys.argv)
        self.backend = CalculatorBackend()
        self.ui = CalculatorUI(self.backend)
        
    def run(self):
        self.ui.show()
        return self.app.exec()

if __name__ == "__main__":
    calculator = CalculatorApp()
    sys.exit(calculator.run())
