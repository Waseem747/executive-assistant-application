from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QTableWidget, QTableWidgetItem,
    QLineEdit, QComboBox, QTextEdit, QGroupBox, QLabel, QDateEdit, QMessageBox
)
from PyQt6.QtCore import Qt
from datetime import datetime


class LeadManagementWidget(QWidget):
    def __init__(self):
        super().__init__()
        self.leads_data = []  # In a real app, this would come from a database
        self.init_ui()
        
    def init_ui(self):
        layout = QVBoxLayout()
        layout.setSpacing(10)
        
        # Title
        title = QLabel("Sales Lead Management")
        title.setStyleSheet("font-size: 18px; font-weight: bold; margin: 10px; color: #e0e0e0;")
        layout.addWidget(title)
        
        # Form for adding/editing leads
        form_group = QGroupBox("Lead Details")
        form_group.setStyleSheet("""
            QGroupBox {
                font-weight: bold;
                border: 1px solid #555555;
                border-radius: 5px;
                margin-top: 10px;
                color: #e0e0e0;
                background-color: #2d2d2d;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 5px 0 5px;
            }
        """)
        form_layout = QVBoxLayout()
        
        # Name
        name_layout = QHBoxLayout()
        name_layout.addWidget(QLabel("Name:"))
        self.name_input = QLineEdit()
        self.name_input.setStyleSheet("""
            QLineEdit {
                background-color: #333333;
                color: #e0e0e0;
                border: 1px solid #555555;
                border-radius: 4px;
                padding: 5px;
            }
        """)
        name_layout.addWidget(self.name_input)
        form_layout.addLayout(name_layout)
        
        # Company
        company_layout = QHBoxLayout()
        company_layout.addWidget(QLabel("Company:"))
        self.company_input = QLineEdit()
        self.company_input.setStyleSheet("""
            QLineEdit {
                background-color: #333333;
                color: #e0e0e0;
                border: 1px solid #555555;
                border-radius: 4px;
                padding: 5px;
            }
        """)
        company_layout.addWidget(self.company_input)
        form_layout.addLayout(company_layout)
        
        # Email
        email_layout = QHBoxLayout()
        email_layout.addWidget(QLabel("Email:"))
        self.email_input = QLineEdit()
        self.email_input.setStyleSheet("""
            QLineEdit {
                background-color: #333333;
                color: #e0e0e0;
                border: 1px solid #555555;
                border-radius: 4px;
                padding: 5px;
            }
        """)
        email_layout.addWidget(self.email_input)
        form_layout.addLayout(email_layout)
        
        # Phone
        phone_layout = QHBoxLayout()
        phone_layout.addWidget(QLabel("Phone:"))
        self.phone_input = QLineEdit()
        self.phone_input.setStyleSheet("""
            QLineEdit {
                background-color: #333333;
                color: #e0e0e0;
                border: 1px solid #555555;
                border-radius: 4px;
                padding: 5px;
            }
        """)
        phone_layout.addWidget(self.phone_input)
        form_layout.addLayout(phone_layout)
        
        # Status
        status_layout = QHBoxLayout()
        status_layout.addWidget(QLabel("Status:"))
        self.status_combo = QComboBox()
        self.status_combo.addItems(["New", "Contacted", "Qualified", "Proposal Sent", "Negotiation", "Closed Won", "Closed Lost"])
        self.status_combo.setStyleSheet("""
            QComboBox {
                background-color: #333333;
                color: #e0e0e0;
                border: 1px solid #555555;
                border-radius: 4px;
                padding: 5px;
            }
            QComboBox::drop-down {
                border: none;
            }
        """)
        status_layout.addWidget(self.status_combo)
        form_layout.addLayout(status_layout)
        
        # Notes
        notes_layout = QHBoxLayout()
        notes_layout.addWidget(QLabel("Notes:"))
        self.notes_input = QTextEdit()
        self.notes_input.setMaximumHeight(100)
        self.notes_input.setStyleSheet("""
            QTextEdit {
                background-color: #333333;
                color: #e0e0e0;
                border: 1px solid #555555;
                border-radius: 4px;
                padding: 5px;
            }
        """)
        notes_layout.addWidget(self.notes_input)
        form_layout.addLayout(notes_layout)
        
        # Buttons
        button_layout = QHBoxLayout()
        self.add_button = QPushButton("Add Lead")
        self.update_button = QPushButton("Update Lead")
        self.delete_button = QPushButton("Delete Lead")
        self.clear_button = QPushButton("Clear Form")
        
        # Style buttons
        for button in [self.add_button, self.update_button, self.delete_button, self.clear_button]:
            button.setStyleSheet("""
                QPushButton {
                    background-color: #333333;
                    color: #e0e0e0;
                    border: 1px solid #555555;
                    border-radius: 4px;
                    padding: 6px 12px;
                }
                QPushButton:hover {
                    background-color: #444444;
                }
                QPushButton:pressed {
                    background-color: #3d6ec9;
                }
            """)
        
        self.add_button.clicked.connect(self.add_lead)
        self.update_button.clicked.connect(self.update_lead)
        self.delete_button.clicked.connect(self.delete_lead)
        self.clear_button.clicked.connect(self.clear_form)
        
        button_layout.addWidget(self.add_button)
        button_layout.addWidget(self.update_button)
        button_layout.addWidget(self.delete_button)
        button_layout.addWidget(self.clear_button)
        button_layout.addStretch()
        
        form_layout.addLayout(button_layout)
        form_group.setLayout(form_layout)
        layout.addWidget(form_group)
        
        # Table for displaying leads
        self.leads_table = QTableWidget()
        self.leads_table.setColumnCount(7)
        self.leads_table.setHorizontalHeaderLabels(["ID", "Name", "Company", "Email", "Phone", "Status", "Notes"])
        self.leads_table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.leads_table.cellClicked.connect(self.load_lead_to_form)
        self.leads_table.setStyleSheet("""
            QTableWidget {
                background-color: #2d2d2d;
                color: #e0e0e0;
                border: 1px solid #555555;
                border-radius: 4px;
            }
            QTableWidget::item {
                padding: 5px;
            }
            QHeaderView::section {
                background-color: #333333;
                color: #e0e0e0;
                padding: 5px;
                border: 1px solid #555555;
            }
        """)
        layout.addWidget(self.leads_table)
        
        # Load sample data
        self.load_sample_data()
        self.refresh_table()
        
        self.setLayout(layout)
        
    def load_sample_data(self):
        # Sample data for demonstration
        self.leads_data = [
            {
                "id": 1,
                "name": "John Smith",
                "company": "Tech Solutions Inc.",
                "email": "john@techsolutions.com",
                "phone": "+1 555 123 4567",
                "status": "Contacted",
                "notes": "Interested in our services"
            },
            {
                "id": 2,
                "name": "Sarah Johnson",
                "company": "Global Enterprises",
                "email": "sarah@globalent.com",
                "phone": "+1 555 987 6543",
                "status": "Proposal Sent",
                "notes": "Waiting for feedback on proposal"
            }
        ]
        
    def refresh_table(self):
        self.leads_table.setRowCount(len(self.leads_data))
        for row, lead in enumerate(self.leads_data):
            self.leads_table.setItem(row, 0, QTableWidgetItem(str(lead["id"])))
            self.leads_table.setItem(row, 1, QTableWidgetItem(lead["name"]))
            self.leads_table.setItem(row, 2, QTableWidgetItem(lead["company"]))
            self.leads_table.setItem(row, 3, QTableWidgetItem(lead["email"]))
            self.leads_table.setItem(row, 4, QTableWidgetItem(lead["phone"]))
            self.leads_table.setItem(row, 5, QTableWidgetItem(lead["status"]))
            self.leads_table.setItem(row, 6, QTableWidgetItem(lead["notes"]))
            
        self.leads_table.resizeColumnsToContents()
        
    def add_lead(self):
        name = self.name_input.text().strip()
        company = self.company_input.text().strip()
        email = self.email_input.text().strip()
        phone = self.phone_input.text().strip()
        status = self.status_combo.currentText()
        notes = self.notes_input.toPlainText().strip()
        
        if not name or not company:
            QMessageBox.warning(self, "Input Error", "Name and Company are required fields.")
            return
            
        new_id = max([lead["id"] for lead in self.leads_data], default=0) + 1
        
        new_lead = {
            "id": new_id,
            "name": name,
            "company": company,
            "email": email,
            "phone": phone,
            "status": status,
            "notes": notes
        }
        
        self.leads_data.append(new_lead)
        self.refresh_table()
        self.clear_form()
        QMessageBox.information(self, "Success", f"Lead '{name}' added successfully!")
        
    def load_lead_to_form(self, row, column):
        if row < len(self.leads_data):
            lead = self.leads_data[row]
            self.name_input.setText(lead["name"])
            self.company_input.setText(lead["company"])
            self.email_input.setText(lead["email"])
            self.phone_input.setText(lead["phone"])
            self.status_combo.setCurrentText(lead["status"])
            self.notes_input.setPlainText(lead["notes"])
            
    def update_lead(self):
        selected_rows = self.leads_table.selectionModel().selectedRows()
        if not selected_rows:
            QMessageBox.warning(self, "Selection Error", "Please select a lead to update.")
            return
            
        row = selected_rows[0].row()
        lead_id = int(self.leads_table.item(row, 0).text())
        
        # Find the lead in our data
        lead_index = None
        for i, lead in enumerate(self.leads_data):
            if lead["id"] == lead_id:
                lead_index = i
                break
                
        if lead_index is not None:
            # Update the lead data
            self.leads_data[lead_index]["name"] = self.name_input.text().strip()
            self.leads_data[lead_index]["company"] = self.company_input.text().strip()
            self.leads_data[lead_index]["email"] = self.email_input.text().strip()
            self.leads_data[lead_index]["phone"] = self.phone_input.text().strip()
            self.leads_data[lead_index]["status"] = self.status_combo.currentText()
            self.leads_data[lead_index]["notes"] = self.notes_input.toPlainText().strip()
            
            self.refresh_table()
            QMessageBox.information(self, "Success", "Lead updated successfully!")
            
    def delete_lead(self):
        selected_rows = self.leads_table.selectionModel().selectedRows()
        if not selected_rows:
            QMessageBox.warning(self, "Selection Error", "Please select a lead to delete.")
            return
            
        row = selected_rows[0].row()
        lead_id = int(self.leads_table.item(row, 0).text())
        lead_name = self.leads_table.item(row, 1).text()
        
        reply = QMessageBox.question(self, "Confirm Delete", 
                                   f"Are you sure you want to delete lead '{lead_name}'?",
                                   QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
        
        if reply == QMessageBox.StandardButton.Yes:
            # Remove from data
            self.leads_data = [lead for lead in self.leads_data if lead["id"] != lead_id]
            self.refresh_table()
            self.clear_form()
            QMessageBox.information(self, "Success", "Lead deleted successfully!")
            
    def clear_form(self):
        self.name_input.clear()
        self.company_input.clear()
        self.email_input.clear()
        self.phone_input.clear()
        self.status_combo.setCurrentIndex(0)
        self.notes_input.clear()
        self.leads_table.clearSelection()