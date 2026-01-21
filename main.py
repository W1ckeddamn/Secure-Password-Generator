from PyQt6.QtWidgets import (QApplication,QMainWindow, QWidget, QVBoxLayout, 
                             QPushButton, QLineEdit, QSlider, QLabel, QCheckBox, QMessageBox)
import sys
from PyQt6.QtCore import Qt
import pyperclip
from generator import generate_secure_password
from functools import wraps

def handle_errors(func):
    @wraps(func)
    def wrapper(self, *args, **kwargs):
        try:
            return func(self, *args, **kwargs)
        except (ValueError, TypeError) as e:
            QMessageBox.warning(self, "Ошибка параметров", str(e))
        except Exception as e:
            QMessageBox.critical(self, "Критическая ошибка", f"Сбой: {e}")
    return wrapper

class PassGenApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Secure Password Generator")
        self.setFixedSize(400, 300)
        
        self.label = QLabel("Generated Password:")
        self.password_display = QLineEdit()
        self.password_display.setReadOnly(True)

        self.copy_button = QPushButton("Copy")
        self.copy_button.clicked.connect(self.copy_password)
        self.generate_button = QPushButton("Generate")
        self.generate_button.clicked.connect(self.generate_password)
        
        self.special_chars_checkbox = QCheckBox("Include Special Characters")
        self.numbers_checkbox = QCheckBox("Include Numbers")
        self.lowercase_checkbox = QCheckBox("Include Lowercase Letters")
        self.uppercase_checkbox = QCheckBox("Include Uppercase Letters")

        self.special_chars_checkbox.stateChanged.connect(self.validate_options)
        self.numbers_checkbox.stateChanged.connect(self.validate_options)
        self.lowercase_checkbox.stateChanged.connect(self.validate_options)
        self.uppercase_checkbox.stateChanged.connect(self.validate_options)

        self.special_chars_checkbox.setChecked(True)
        self.numbers_checkbox.setChecked(True)
        self.lowercase_checkbox.setChecked(True)
        self.uppercase_checkbox.setChecked(True)
        
        self.length_slider = QSlider(Qt.Orientation.Horizontal)
        self.length_slider.setMinimum(8)
        self.length_slider.setMaximum(32)
        self.length_slider.setValue(12)
        self.length_slider.valueChanged.connect(self.update_length_label)
        self.length_label = QLabel(f"Длина: {self.length_slider.value()}")
        layout = QVBoxLayout()
        
        layout.addWidget(self.label)
        layout.addWidget(self.password_display)
        
        layout.addWidget(self.length_label)
        layout.addWidget(self.length_slider)
        
        layout.addWidget(self.special_chars_checkbox)
        layout.addWidget(self.numbers_checkbox)
        layout.addWidget(self.lowercase_checkbox)
        layout.addWidget(self.uppercase_checkbox)
        
        layout.addWidget(self.generate_button)
        layout.addWidget(self.copy_button)
        container = QWidget()
        container.setLayout(layout)
        self.setCentralWidget(container)

    def validate_options(self):
        if not (self.special_chars_checkbox.isChecked() or 
                self.numbers_checkbox.isChecked() or 
                self.lowercase_checkbox.isChecked() or 
                self.uppercase_checkbox.isChecked()):
            self.generate_button.setDisabled(True)
        else:
            self.generate_button.setDisabled(False)
            
    def copy_password(self):
        pyperclip.copy(self.password_display.text())

    def update_length_label(self):
        self.length_label.setText(f"Длина: {self.length_slider.value()}")
        
    @handle_errors
    def generate_password(self, *args, **kwargs):
        try:
            length = self.length_slider.value()
            params = {
                "special_chars": self.special_chars_checkbox.isChecked(),
                "numbers": self.numbers_checkbox.isChecked(),
                "lowercase": self.lowercase_checkbox.isChecked(),
                "uppercase": self.uppercase_checkbox.isChecked()
            }
            password = generate_secure_password(length, **params)
            self.password_display.setText(password)
        except ValueError as e:
            QMessageBox.critical(self, "Error", str(e))

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = PassGenApp()
    window.show()
    sys.exit(app.exec())