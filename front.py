
from PySide6.QtWidgets import (QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
                              QGridLayout, QPushButton, QLineEdit, QTabWidget,
                              QLabel, QMessageBox, QGroupBox, QSizePolicy,
                              QFrame, QScrollArea)
from PySide6.QtCore import Qt, QSize, QEvent
from PySide6.QtGui import QFont, QPalette, QColor, QKeyEvent
import math

class CleanButton(QPushButton):
    def __init__(self, text, color="#4CAF50", text_color="white", font_size=14, 
                 width=70, height=50):
        super().__init__(text)
        
        self.setFixedSize(width, height)
        self.color = color
        self.text_color = text_color
        
        font = QFont("Arial", font_size, QFont.Bold)
        self.setFont(font)
        
        self.setStyleSheet(f"""
            QPushButton {{
                background-color: {color};
                color: {text_color};
                border: 2px solid {self._darken_color(color, 30)};
                border-radius: 8px;
                font-weight: bold;
                min-width: {width}px;
                min-height: {height}px;
            }}
            QPushButton:hover {{
                background-color: {self._lighten_color(color, 20)};
                border: 2px solid {self._lighten_color(color, 40)};
            }}
            QPushButton:pressed {{
                background-color: {self._darken_color(color, 20)};
                padding: 1px;
            }}
        """)
    
    def _darken_color(self, color, amount):
        colors = color.strip("#")
        r, g, b = int(colors[0:2], 16), int(colors[2:4], 16), int(colors[4:6], 16)
        r = max(0, r - amount)
        g = max(0, g - amount)
        b = max(0, b - amount)
        return f"#{r:02x}{g:02x}{b:02x}"
    
    def _lighten_color(self, color, amount):
        colors = color.strip("#")
        r, g, b = int(colors[0:2], 16), int(colors[2:4], 16), int(colors[4:6], 16)
        r = min(255, r + amount)
        g = min(255, g + amount)
        b = min(255, b + amount)
        return f"#{r:02x}{g:02x}{b:02x}"

class CleanDisplay(QLineEdit):
    def __init__(self):
        super().__init__()
        self.setReadOnly(False)
        self.setAlignment(Qt.AlignRight)
        
        font = QFont("Consolas", 22, QFont.Bold)  # Larger font
        self.setFont(font)
        
        self.setStyleSheet("""
            QLineEdit {
                background-color: #1a1a1a;
                color: #00cc66;
                border: 2px solid #4CAF50;
                border-radius: 10px;
                padding: 15px 20px;
                font-weight: bold;
                font-size: 22px;
                selection-background-color: #4CAF50;
            }
            QLineEdit:focus {
                border-color: #00cc66;
            }
        """)
        
        self.setFixedHeight(80)
        self.setText("0")

class CalculatorUI(QMainWindow):
    def __init__(self, backend):
        super().__init__()
        self.backend = backend
        self.display = None
        self.setup_ui()
        self.connect_signals()
        
    def setup_ui(self):
        self.setWindowTitle("ACalculatorZ v10.11.97")
        self.setFixedSize(680, 800)
        
        # Set clean theme
        self.set_clean_theme()
        
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout(central_widget)
        main_layout.setSpacing(10)
        main_layout.setContentsMargins(15, 15, 15, 15)
        
        # Header
        header = QLabel("ACalculatorZ v10.11.97")
        header.setAlignment(Qt.AlignCenter)
        header.setStyleSheet("""
            QLabel {
                color: #4CAF50;
                font-size: 22px;
                font-weight: bold;
                padding: 10px;
                background-color: #2a2a2a;
                border-radius: 8px;
                border: 1px solid #4CAF50;
            }
        """)
        header.setFixedHeight(50)
        main_layout.addWidget(header)
        
        # Create display area that will be shown only in Basic and Scientific tabs
        self.display_container = QWidget()
        display_layout = QVBoxLayout(self.display_container)
        display_layout.setSpacing(8)
        
        # Display
        self.display = CleanDisplay()
        display_layout.addWidget(self.display)
        
        # Memory indicator
        self.memory_indicator = QLabel("")
        self.memory_indicator.setAlignment(Qt.AlignRight)
        self.memory_indicator.setStyleSheet("color: #FF9800; font-weight: bold; font-size: 12px;")
        self.memory_indicator.setFixedHeight(20)
        display_layout.addWidget(self.memory_indicator)
        
        # Initially show display
        main_layout.addWidget(self.display_container)
        
        # Create tab widget
        self.tabs = QTabWidget()
        self.tabs.currentChanged.connect(self.on_tab_changed)
        self.tabs.setStyleSheet("""
            QTabWidget::pane {
                border: 1px solid #4CAF50;
                border-radius: 8px;
                background-color: #2a2a2a;
            }
            QTabBar::tab {
                background-color: #333333;
                color: white;
                padding: 8px 16px;
                border: 1px solid #4CAF50;
                border-radius: 6px;
                margin: 2px;
                font-weight: bold;
            }
            QTabBar::tab:selected {
                background-color: #4CAF50;
                color: white;
            }
            QTabBar::tab:hover {
                background-color: #45a049;
            }
        """)
        
        main_layout.addWidget(self.tabs)
        
        # Footer
        footer = QLabel("Created by AZT")
        footer.setAlignment(Qt.AlignCenter)
        footer.setStyleSheet("""
            QLabel {
                color: #888888;
                font-size: 12px;
                padding: 5px;
                font-style: italic;
            }
        """)
        footer.setFixedHeight(30)
        main_layout.addWidget(footer)
        
        # Create different calculator modes
        self.setup_basic_calculator()
        self.setup_scientific_calculator()
        self.setup_equation_solver()
        self.setup_advanced_features()
        
        # Status bar
        self.statusBar().showMessage("Ready - Use keyboard for input | F1 for help")
    
    def on_tab_changed(self, index):
        """Show display only for Basic and Scientific tabs"""
        if index == 0 or index == 1:  # Basic or Scientific
            self.display_container.show()
        else:  # Equations or Advanced
            self.display_container.hide()
    
    def set_clean_theme(self):
        self.setStyleSheet("""
            QMainWindow {
                background-color: #2d2d2d;
                color: white;
            }
            QGroupBox {
                color: #4CAF50;
                font-weight: bold;
                font-size: 13px;
                border: 1px solid #4CAF50;
                border-radius: 8px;
                margin-top: 10px;
                padding-top: 10px;
                background-color: #2a2a2a;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 8px 0 8px;
                background-color: #4CAF50;
                color: white;
                border-radius: 4px;
            }
            QLineEdit {
                padding: 12px;
                font-size: 16px;
                border: 1px solid #4CAF50;
                border-radius: 6px;
                background-color: #1a1a1a;
                color: white;
            }
        """)
    
    def setup_basic_calculator(self):
        basic_tab = QWidget()
        layout = QVBoxLayout(basic_tab)
        layout.setSpacing(10)
        
        # Number pad with clean layout
        grid_layout = QGridLayout()
        grid_layout.setSpacing(6)
        grid_layout.setContentsMargins(5, 5, 5, 5)
        
        # Number buttons - larger for better visibility
        numbers = [
            ('7', 0, 0), ('8', 0, 1), ('9', 0, 2),
            ('4', 1, 0), ('5', 1, 1), ('6', 1, 2),
            ('1', 2, 0), ('2', 2, 1), ('3', 2, 2),
            ('0', 3, 0), ('.', 3, 1), ('±', 3, 2)
        ]
        
        for text, row, col in numbers:
            if text == '±':
                btn = CleanButton(text, "#FF9800", "white", 16, 75, 60)
                btn.clicked.connect(self.plus_minus_clicked)
            else:
                btn = CleanButton(text, "#2196F3", "white", 16, 75, 60)
                btn.clicked.connect(lambda checked, t=text: self.number_clicked(t))
            grid_layout.addWidget(btn, row, col)
        
        # Operation buttons
        operations = [
            ('C', 0, 3, "#f44336"), ('⌫', 0, 4, "#FF9800"),
            ('/', 1, 3, "#FF9800"), ('×', 1, 4, "#FF9800"),
            ('-', 2, 3, "#FF9800"), ('+', 2, 4, "#FF9800"),
            ('=', 3, 3, "#4CAF50"), ('√', 3, 4, "#9C27B0")
        ]
        
        for text, row, col, color in operations:
            btn = CleanButton(text, color, "white", 16, 75, 60)
            if text == '=':
                btn.clicked.connect(self.equals_clicked)
            elif text == 'C':
                btn.clicked.connect(self.clear_clicked)
            elif text == '⌫':
                btn.clicked.connect(self.backspace_clicked)
            elif text == '√':
                btn.clicked.connect(lambda: self.scientific_clicked('√'))
            else:
                btn.clicked.connect(lambda checked, t=text: self.operation_clicked(t))
            grid_layout.addWidget(btn, row, col)
        
        layout.addLayout(grid_layout)
        layout.addStretch()
        self.tabs.addTab(basic_tab, "Basic")
    
    def setup_scientific_calculator(self):
        sci_tab = QWidget()
        layout = QVBoxLayout(sci_tab)
        
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setStyleSheet("QScrollArea { border: none; background: transparent; }")
        
        scroll_content = QWidget()
        scroll_layout = QVBoxLayout(scroll_content)
        scroll_layout.setSpacing(10)
        
        # Trigonometric functions
        trig_group = QGroupBox("Trigonometric Functions")
        trig_layout = QGridLayout(trig_group)
        trig_layout.setSpacing(5)
        
        trig_funcs = [
            ('sin', 0, 0), ('cos', 0, 1), ('tan', 0, 2), 
            ('sinh', 1, 0), ('cosh', 1, 1), ('tanh', 1, 2),
            ('cot', 2, 0), ('coth', 2, 1), ('π', 2, 2)
        ]
        
        for text, row, col in trig_funcs:
            btn = CleanButton(text, "#9C27B0", "white", 14, 90, 50)
            btn.clicked.connect(lambda checked, t=text: self.scientific_clicked(t))
            trig_layout.addWidget(btn, row, col)
        
        scroll_layout.addWidget(trig_group)
        
        # Mathematical functions
        math_group = QGroupBox("Mathematical Functions")
        math_layout = QGridLayout(math_group)
        math_layout.setSpacing(5)
        
        math_funcs = [
            ('x²', 0, 0), ('x³', 0, 1), ('√', 0, 2),
            ('log', 1, 0), ('ln', 1, 1), ('e', 1, 2),
            ('n!', 2, 0), ('1/x', 2, 1), ('^', 2, 2)
        ]
        
        for text, row, col in math_funcs:
            btn = CleanButton(text, "#2196F3", "white", 14, 90, 50)
            if text == '^':
                btn.clicked.connect(lambda: self.operation_clicked('^'))
            else:
                btn.clicked.connect(lambda checked, t=text: self.scientific_clicked(t))
            math_layout.addWidget(btn, row, col)
        
        scroll_layout.addWidget(math_group)
        
        # Memory functions
        memory_group = QGroupBox("Memory Functions")
        memory_layout = QGridLayout(memory_group)
        memory_layout.setSpacing(5)
        
        memory_funcs = [
            ('MC', 0, 0), ('MR', 0, 1), ('M+', 0, 2),
            ('M-', 1, 0), ('MS', 1, 1), ('M⏻', 1, 2)
        ]
        
        for text, row, col in memory_funcs:
            btn = CleanButton(text, "#FF9800", "white", 14, 90, 50)
            btn.clicked.connect(lambda checked, t=text: self.memory_clicked(t))
            memory_layout.addWidget(btn, row, col)
        
        scroll_layout.addWidget(memory_group)
        scroll_layout.addStretch()
        
        scroll.setWidget(scroll_content)
        layout.addWidget(scroll)
        self.tabs.addTab(sci_tab, "Scientific")
    
    def setup_equation_solver(self):
        eq_tab = QWidget()
        layout = QVBoxLayout(eq_tab)
        layout.setSpacing(10)
        
        # 2x2 Linear equations
        linear_group = QGroupBox("2×2 Linear Equations")
        linear_layout = QVBoxLayout(linear_group)
        
        info_label = QLabel("Format: a₁x + b₁y = c₁, a₂x + b₂y = c₂")
        info_label.setStyleSheet("color: #cccccc; font-size: 11px; padding: 5px;")
        linear_layout.addWidget(info_label)
        
        self.linear_input = QLineEdit()
        self.linear_input.setPlaceholderText("Enter: a1, b1, c1, a2, b2, c2")
        self.linear_input.setStyleSheet("font-size: 16px;")  # Larger font
        linear_layout.addWidget(self.linear_input)
        
        linear_btn_layout = QHBoxLayout()
        solve_linear_btn = CleanButton("Solve", "#4CAF50", "white", 14, 90, 45)
        clear_linear_btn = CleanButton("Clear", "#f44336", "white", 14, 90, 45)
        help_linear_btn = CleanButton("Help", "#2196F3", "white", 14, 90, 45)
        
        solve_linear_btn.clicked.connect(self.solve_linear)
        clear_linear_btn.clicked.connect(lambda: self.linear_input.clear())
        help_linear_btn.clicked.connect(self.help_linear)
        
        linear_btn_layout.addWidget(solve_linear_btn)
        linear_btn_layout.addWidget(clear_linear_btn)
        linear_btn_layout.addWidget(help_linear_btn)
        linear_layout.addLayout(linear_btn_layout)
        
        layout.addWidget(linear_group)
        
        # 3x3 Linear equations
        cubic_group = QGroupBox("3×3 Linear Equations")
        cubic_layout = QVBoxLayout(cubic_group)
        
        info_label2 = QLabel("Format: a₁x + b₁y + c₁z = d₁, a₂x + b₂y + c₂z = d₂, a₃x + b₃y + c₃z = d₃")
        info_label2.setStyleSheet("color: #cccccc; font-size: 11px; padding: 5px;")
        cubic_layout.addWidget(info_label2)
        
        self.cubic_input = QLineEdit()
        self.cubic_input.setPlaceholderText("Enter: a1, b1, c1, d1, a2, b2, c2, d2, a3, b3, c3, d3")
        self.cubic_input.setStyleSheet("font-size: 16px;")  # Larger font
        cubic_layout.addWidget(self.cubic_input)
        
        cubic_btn_layout = QHBoxLayout()
        solve_cubic_btn = CleanButton("Solve", "#4CAF50", "white", 14, 90, 45)
        clear_cubic_btn = CleanButton("Clear", "#f44336", "white", 14, 90, 45)
        help_cubic_btn = CleanButton("Help", "#2196F3", "white", 14, 90, 45)
        
        solve_cubic_btn.clicked.connect(self.solve_cubic)
        clear_cubic_btn.clicked.connect(lambda: self.cubic_input.clear())
        help_cubic_btn.clicked.connect(self.help_cubic)
        
        cubic_btn_layout.addWidget(solve_cubic_btn)
        cubic_btn_layout.addWidget(clear_cubic_btn)
        cubic_btn_layout.addWidget(help_cubic_btn)
        cubic_layout.addLayout(cubic_btn_layout)
        
        layout.addWidget(cubic_group)
        layout.addStretch()
        
        self.tabs.addTab(eq_tab, "Equations")
    
    def setup_advanced_features(self):
        adv_tab = QWidget()
        layout = QVBoxLayout(adv_tab)
        layout.setSpacing(10)
        
        # Advanced functions
        fpl_group = QGroupBox("Advanced Functions")
        fpl_layout = QVBoxLayout(fpl_group)
        
        info_label = QLabel("Factorial, Power, and Logarithm calculations")
        info_label.setStyleSheet("color: #cccccc; font-size: 11px; padding: 5px;")
        fpl_layout.addWidget(info_label)
        
        self.fpl_input = QLineEdit()
        self.fpl_input.setPlaceholderText("Enter values for factorial, power, or logarithm")
        self.fpl_input.setStyleSheet("font-size: 16px;")  # Larger font
        fpl_layout.addWidget(self.fpl_input)
        
        fpl_btn_layout = QGridLayout()
        fpl_btn_layout.setSpacing(5)
        
        fact_btn = CleanButton("Factorial", "#9C27B0", "white", 14, 110, 45)
        power_btn = CleanButton("Power", "#9C27B0", "white", 14, 110, 45)
        log_btn = CleanButton("Logarithm", "#9C27B0", "white", 14, 110, 45)
        clear_fpl_btn = CleanButton("Clear", "#f44336", "white", 14, 110, 45)
        help_fpl_btn = CleanButton("Help", "#2196F3", "white", 14, 110, 45)
        
        fact_btn.clicked.connect(self.calculate_factorial)
        power_btn.clicked.connect(self.calculate_power)
        log_btn.clicked.connect(self.calculate_logarithm)
        clear_fpl_btn.clicked.connect(lambda: self.fpl_input.clear())
        help_fpl_btn.clicked.connect(self.help_fpl)
        
        fpl_btn_layout.addWidget(fact_btn, 0, 0)
        fpl_btn_layout.addWidget(power_btn, 0, 1)
        fpl_btn_layout.addWidget(log_btn, 0, 2)
        fpl_btn_layout.addWidget(clear_fpl_btn, 1, 0, 1, 2)
        fpl_btn_layout.addWidget(help_fpl_btn, 1, 2)
        
        fpl_layout.addLayout(fpl_btn_layout)
        layout.addWidget(fpl_group)
        
        # Linear equation solver
        linear_eq_group = QGroupBox("Linear Equation Solver")
        linear_eq_layout = QVBoxLayout(linear_eq_group)
        
        info_label2 = QLabel("Solve equations like: 2x + 3x - 5x = 10")
        info_label2.setStyleSheet("color: #cccccc; font-size: 11px; padding: 5px;")
        linear_eq_layout.addWidget(info_label2)
        
        self.linear_eq_input = QLineEdit()
        self.linear_eq_input.setPlaceholderText("Example: 2x + 3x - 5x = 10")
        self.linear_eq_input.setStyleSheet("font-size: 16px;")  # Larger font
        linear_eq_layout.addWidget(self.linear_eq_input)
        
        linear_eq_btn_layout = QHBoxLayout()
        solve_linear_eq_btn = CleanButton("Solve", "#4CAF50", "white", 14, 90, 45)
        clear_linear_eq_btn = CleanButton("Clear", "#f44336", "white", 14, 90, 45)
        help_linear_eq_btn = CleanButton("Help", "#2196F3", "white", 14, 90, 45)
        
        solve_linear_eq_btn.clicked.connect(self.solve_linear_equation)
        clear_linear_eq_btn.clicked.connect(lambda: self.linear_eq_input.clear())
        help_linear_eq_btn.clicked.connect(self.help_linear_eq)
        
        linear_eq_btn_layout.addWidget(solve_linear_eq_btn)
        linear_eq_btn_layout.addWidget(clear_linear_eq_btn)
        linear_eq_btn_layout.addWidget(help_linear_eq_btn)
        linear_eq_layout.addLayout(linear_eq_btn_layout)
        
        layout.addWidget(linear_eq_group)
        layout.addStretch()
        
        self.tabs.addTab(adv_tab, "Advanced")
    
    def connect_signals(self):
        # Install event filter for keyboard support
        if self.display:
            self.display.installEventFilter(self)
        self.installEventFilter(self)
    
    def eventFilter(self, obj, event):
        if event.type() == QEvent.KeyPress:
            self.handle_key_press(event)
            return True
        return super().eventFilter(obj, event)
    
    def handle_key_press(self, event):
        key = event.key()
        text = event.text()
        
        # Only process keyboard input if we're on Basic/Scientific tab and have display
        if self.tabs.currentIndex() in [0, 1] and self.display:
            # Numbers and decimal point
            if text in '0123456789':
                self.number_clicked(text)
            elif text == '.':
                self.number_clicked('.')
            
            # Basic operations
            elif key == Qt.Key_Plus:
                self.operation_clicked('+')
            elif key == Qt.Key_Minus:
                self.operation_clicked('-')
            elif key == Qt.Key_Asterisk:
                self.operation_clicked('*')
            elif key == Qt.Key_Slash:
                self.operation_clicked('/')
            elif key in (Qt.Key_Equal, Qt.Key_Return, Qt.Key_Enter):
                self.equals_clicked()
            
            # Special keys
            elif key == Qt.Key_Backspace:
                self.backspace_clicked()
            elif key == Qt.Key_Escape:
                self.clear_clicked()
            elif key == Qt.Key_AsciiCircum:
                self.operation_clicked('^')
        
        # Help (works in all tabs)
        elif key == Qt.Key_F1:
            self.show_keyboard_help()
    
    def show_keyboard_help(self):
        help_text = """
        🎹 Keyboard Shortcuts (Basic/Scientific Tabs Only):
        
        Numbers: 0-9, . 
        Operations: +, -, *, /
        Enter or = : Calculate
        Backspace: Delete last character
        Escape: Clear display
        ^ : Power operation
        
        F1: Show this help
        """
        QMessageBox.information(self, "Keyboard Shortcuts", help_text)
    
    def number_clicked(self, number):
        if self.display:
            current = self.display.text()
            if current == "0" or current == "Error":
                self.display.setText(number)
            else:
                self.display.setText(current + number)
    
    def operation_clicked(self, operation):
        if self.display:
            current = self.display.text()
            if current and current[-1] not in ['+', '-', '*', '/', '^']:
                display_op = operation
                if operation == '*':
                    display_op = '×'
                elif operation == '/':
                    display_op = '÷'
                
                self.display.setText(current + display_op)
    
    def equals_clicked(self):
        if self.display:
            try:
                expression = self.display.text().replace('×', '*').replace('÷', '/')
                result = self.backend.calculate_expression(expression)
                self.display.setText(str(result))
                self.statusBar().showMessage(f"Calculated: {expression} = {result}")
            except Exception as e:
                self.display.setText("Error")
                self.statusBar().showMessage(f"Calculation error: {str(e)}")
    
    def clear_clicked(self):
        if self.display:
            self.display.setText("0")
            self.statusBar().showMessage("Display cleared")
    
    def backspace_clicked(self):
        if self.display:
            current = self.display.text()
            if len(current) > 1:
                self.display.setText(current[:-1])
            else:
                self.display.setText("0")
    
    def plus_minus_clicked(self):
        if self.display:
            current = self.display.text()
            if current and current != "0":
                if current[0] == '-':
                    self.display.setText(current[1:])
                else:
                    self.display.setText('-' + current)
    
    def scientific_clicked(self, func):
        if self.display:
            try:
                current = self.display.text()
                if current == "Error":
                    current = "0"
                
                result = self.backend.scientific_function(func, float(current))
                self.display.setText(str(result))
                self.statusBar().showMessage(f"{func}({current}) = {result}")
            except Exception as e:
                self.display.setText("Error")
                self.statusBar().showMessage(f"Math error: {str(e)}")
    
    def memory_clicked(self, func):
        if self.display:
            try:
                current = float(self.display.text())
                if func == 'MS':
                    self.backend.memory_store(current)
                    self.memory_indicator.setText("M")
                elif func == 'MR':
                    self.display.setText(str(self.backend.memory_recall()))
                elif func == 'M+':
                    self.backend.memory_add(current)
                elif func == 'M-':
                    self.backend.memory_subtract(current)
                elif func in ['MC', 'M⏻']:
                    self.backend.memory_clear()
                    self.memory_indicator.setText("")
                
                self.statusBar().showMessage(f"Memory {func} executed")
            except:
                self.statusBar().showMessage("Memory operation failed")
    
    def solve_linear(self):
        try:
            input_text = self.linear_input.text()
            result = self.backend.solve_2x2_linear(input_text)
            self.linear_input.setText(result)
            self.statusBar().showMessage("2x2 system solved successfully")
        except Exception as e:
            QMessageBox.warning(self, "Error", f"Invalid input format!\n\n{str(e)}\n\nFormat: a1,b1,c1,a2,b2,c2\nExample: 1,2,3,4,5,6")
    
    def solve_cubic(self):
        try:
            input_text = self.cubic_input.text()
            result = self.backend.solve_3x3_linear(input_text)
            self.cubic_input.setText(result)
            self.statusBar().showMessage("3x3 system solved successfully")
        except Exception as e:
            QMessageBox.warning(self, "Error", f"Invalid input format!\n\n{str(e)}\n\nFormat: a1,b1,c1,d1,a2,b2,c2,d2,a3,b3,c3,d3")
    
    def calculate_factorial(self):
        try:
            input_text = self.fpl_input.text()
            result = self.backend.calculate_factorial(input_text)
            self.fpl_input.setText(str(result))
            self.statusBar().showMessage("Factorial calculated")
        except Exception as e:
            QMessageBox.warning(self, "Error", f"Invalid input for factorial!\n\n{str(e)}")
    
    def calculate_power(self):
        try:
            input_text = self.fpl_input.text()
            result = self.backend.calculate_power(input_text)
            self.fpl_input.setText(str(result))
            self.statusBar().showMessage("Power calculated")
        except Exception as e:
            QMessageBox.warning(self, "Error", f"Invalid input for power!\n\n{str(e)}")
    
    def calculate_logarithm(self):
        try:
            input_text = self.fpl_input.text()
            result = self.backend.calculate_logarithm(input_text)
            self.fpl_input.setText(str(result))
            self.statusBar().showMessage("Logarithm calculated")
        except Exception as e:
            QMessageBox.warning(self, "Error", f"Invalid input for logarithm!\n\n{str(e)}")
    
    def solve_linear_equation(self):
        try:
            input_text = self.linear_eq_input.text()
            result = self.backend.solve_linear_equation(input_text)
            self.linear_eq_input.setText(result)
            self.statusBar().showMessage("Linear equation solved")
        except Exception as e:
            QMessageBox.warning(self, "Error", f"Invalid equation format!\n\n{str(e)}")
    
    def help_linear(self):
        QMessageBox.information(self, "2x2 Linear Equations Help", 
                               "Enter coefficients as: a1,b1,c1,a2,b2,c2\n\n"
                               "Where:\n"
                               "a1*x + b1*y = c1\n"
                               "a2*x + b2*y = c2\n\n"
                               "Example: 1,2,3,4,5,6")
    
    def help_cubic(self):
        QMessageBox.information(self, "3x3 Linear Equations Help", 
                               "Enter coefficients as: a1,b1,c1,d1,a2,b2,c2,d2,a3,b3,c3,d3\n\n"
                               "Where:\n"
                               "a1*x + b1*y + c1*z = d1\n"
                               "a2*x + b2*y + c2*z = d2\n"
                               "a3*x + b3*y + c3*z = d3\n\n"
                               "Example: 1,2,3,4,5,6,7,8,9,10,11,12")
    
    def help_fpl(self):
        QMessageBox.information(self, "Advanced Functions Help", 
                               "Factorial: Enter a positive integer\n"
                               "  Example: 5\n\n"
                               "Power: Enter base,exponent\n"
                               "  Example: 2,3 (for 2³)\n\n"
                               "Logarithm: Enter value,base\n"
                               "  Example: 8,2 (for log₂8)")
    
    def help_linear_eq(self):
        QMessageBox.information(self, "Linear Equation Help", 
                               "Enter linear equation in format:\n"
                               "ax + bx + cx = d\n\n"
                               "Example: 2x + 3x - 5x = 10\n"
                               "Example: 1.2x + -5x + 234x = 456756.563")
