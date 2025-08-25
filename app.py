# App design 
# pip install pyqt6

from PyQt6.QtWidgets import (
    QWidget, QLabel, QPushButton, QLineEdit, QComboBox, QDateEdit,
    QTableWidget, QVBoxLayout, QHBoxLayout, QMessageBox, QTableWidgetItem, QHeaderView
)
from PyQt6.QtCore import QDate, Qt
from database import fetch_expenses, add_expenses, delete_expenses


class ExpenseApp(QWidget):
    def __init__(self):
        super().__init__()
        self.settings()
        self.initUI()
        self.load_table_data()
        self.apply_styles()
        
    def settings(self):
        self.setGeometry(750, 300, 550, 500)
        self.setWindowTitle("Expense Tracker App")
        
    # Design
    def initUI(self):
        # Create all objects
        self.date_box = QDateEdit()
        self.date_box.setDate(QDate.currentDate())
        self.dropdown = QComboBox()
        self.amount = QLineEdit()
        self.description = QLineEdit()
        
        self.btn_add = QPushButton("Add Expense")
        self.btn_delete = QPushButton("Delete Expense")
        
        self.table = QTableWidget(0, 5)
        self.table.setHorizontalHeaderLabels(["ID", "Date", "Category", "Amount", "Description"])
        # auto-resize table
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)

        # Add Widgets to a layout
        self.setup_layout()
        
        self.populate_dropdown()
        self.btn_add.clicked.connect(self.add_expense)
        self.btn_delete.clicked.connect(self.delete_expense)
        
    def setup_layout(self):
        master = QVBoxLayout()
        row1 = QHBoxLayout()
        row2 = QHBoxLayout()
        row3 = QHBoxLayout()
        
        # Row 1
        row1.addWidget(QLabel("Date"))
        row1.addWidget(self.date_box)
        row1.addWidget(QLabel("Category"))
        row1.addWidget(self.dropdown)
        
        # Row 2
        row2.addWidget(QLabel("Amount"))
        row2.addWidget(self.amount)
        row2.addWidget(QLabel("Description"))
        row2.addWidget(self.description)
        
        # Row 3
        row3.addWidget(self.btn_add)
        row3.addWidget(self.btn_delete)
        
        master.addLayout(row1)
        master.addLayout(row2)
        master.addLayout(row3)
        master.addWidget(self.table)
        
        self.setLayout(master)
          
    
    def apply_styles(self):
        self.setStyleSheet("""
                           
                                /* Base styling */
                                QWidget {
                                    background-color: #121212;
                                    font-family: "Segoe UI", Arial, sans-serif;
                                    font-size: 14px;
                                    color: #e0e0e0;
                                }

                                /* Headings for labels */
                                QLabel {
                                    font-size: 16px;
                                    color: #ffffff;
                                    font-weight: bold;
                                    padding: 5px;
                                }

                                /* Styling for input fields */
                                QLineEdit, QComboBox, QDateEdit {
                                    background-color: #1e1e1e;
                                    font-size: 14px;
                                    color: #f1f1f1;
                                    border: 1px solid #3c3c3c;
                                    border-radius: 6px;
                                    padding: 6px;
                                }
                                QLineEdit:hover, QComboBox:hover, QDateEdit:hover {
                                    border: 1px solid #4cafef;
                                }
                                QLineEdit:focus, QComboBox:focus, QDateEdit:focus {
                                    border: 1px solid #2196f3;
                                    background-color: #2a2a2a;
                                }

                                /* Table styling */
                                QTableWidget {
                                    background-color: #1e1e1e;
                                    alternate-background-color: #2a2a2a;
                                    gridline-color: #3a3a3a;
                                    selection-background-color: #2196f3;
                                    selection-color: #ffffff;
                                    font-size: 14px;
                                    border: 1px solid #3c3c3c;
                                }
                                QHeaderView::section {
                                    background-color: #2196f3;
                                    color: #ffffff;
                                    font-weight: bold;
                                    padding: 6px;
                                    border: none;
                                }

                                /* Scroll bar styling */
                                QScrollBar:vertical {
                                    width: 12px;
                                    background-color: #1a1a1a;
                                    border: none;
                                }
                                QScrollBar::handle:vertical {
                                    background-color: #4cafef;
                                    min-height: 20px;
                                    border-radius: 6px;
                                }
                                QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
                                    background: none;
                                }

                                /* Buttons */
                                QPushButton {
                                    background-color: #2196f3;
                                    color: #ffffff;
                                    padding: 10px 16px;
                                    border-radius: 6px;
                                    font-size: 14px;
                                    font-weight: 600;
                                    border: none;
                                    transition: background-color 0.3s;
                                }
                                QPushButton:hover {
                                    background-color: #1976d2;
                                }
                                QPushButton:pressed {
                                    background-color: #1565c0;
                                }
                                QPushButton:disabled {
                                    background-color: #2c2c2c;
                                    color: #777;
                                }

                                /* Tooltip styling */
                                QToolTip {
                                    background-color: #333333;
                                    color: #ffffff;
                                    border: 1px solid #555;
                                    font-size: 12px;
                                    padding: 6px;
                                    border-radius: 4px;
}
                           
                           """)
    
    
          
    def populate_dropdown(self):
        categories = ["Food", "Rent", "Bills", "Entertainment", "Shopping", "Other"]
        self.dropdown.addItems(categories)  
        
    def load_table_data(self):
        expenses = fetch_expenses()
        
        self.table.setRowCount(0)
        for row_idx, expense in enumerate(expenses):
            self.table.insertRow(row_idx)
            for col_idx, data in enumerate(expense):
                self.table.setItem(row_idx, col_idx, QTableWidgetItem(str(data))) 
     
    def clear_inputs(self):
        self.date_box.setDate(QDate.currentDate())
        self.dropdown.setCurrentIndex(0)
        self.amount.clear()
        self.description.clear()
                
    def add_expense(self):
        date = self.date_box.date().toString("yyyy-MM-dd")
        category = self.dropdown.currentText()
        amount = self.amount.text()
        description = self.description.text()
        
        if not amount or not description:
            QMessageBox.warning(self, "Input Error", "Amount and Description can't be empty")
            return

        # Ensure amount is numeric
        if not amount.isdigit():
            QMessageBox.warning(self, "Input Error", "Amount must be a number")
            return
        
        if add_expenses(date, category, amount, description):
            self.load_table_data()
            self.clear_inputs()
        else:
            QMessageBox.critical(self, "Error", "Failed to add expense")
        
    def delete_expense(self):
        selected_row = self.table.currentRow()
        if selected_row == -1:
            QMessageBox.warning(self, "Uh oh", "You need to choose a row to delete.")
            return
        
        expense_id = int(self.table.item(selected_row, 0).text())
        confirm = QMessageBox.question(
            self,
            "Confirm",
            "Are you sure you want to delete?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        
        if confirm == QMessageBox.StandardButton.Yes and delete_expenses(expense_id):
            self.load_table_data()
