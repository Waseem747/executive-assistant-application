from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QTableWidget, QTableWidgetItem,
    QLineEdit, QTextEdit, QGroupBox, QLabel, QComboBox, QMessageBox
)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QColor


class EmailTrackingWidget(QWidget):
    def __init__(self):
        super().__init__()
        self.emails_data = []  # In a real app, this would come from a database or Gmail API
        self.init_ui()
        
    def init_ui(self):
        layout = QVBoxLayout()
        layout.setSpacing(10)
        
        # Title
        title = QLabel("Email Tracking")
        title.setStyleSheet("font-size: 18px; font-weight: bold; margin: 10px; color: #e0e0e0;")
        layout.addWidget(title)
        
        # Form for adding/editing emails
        form_group = QGroupBox("Email Details")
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
        
        # Subject
        subject_layout = QHBoxLayout()
        subject_layout.addWidget(QLabel("Subject:"))
        self.subject_input = QLineEdit()
        self.subject_input.setStyleSheet("""
            QLineEdit {
                background-color: #333333;
                color: #e0e0e0;
                border: 1px solid #555555;
                border-radius: 4px;
                padding: 5px;
            }
        """)
        subject_layout.addWidget(self.subject_input)
        form_layout.addLayout(subject_layout)
        
        # Recipient
        recipient_layout = QHBoxLayout()
        recipient_layout.addWidget(QLabel("Recipient:"))
        self.recipient_input = QLineEdit()
        self.recipient_input.setStyleSheet("""
            QLineEdit {
                background-color: #333333;
                color: #e0e0e0;
                border: 1px solid #555555;
                border-radius: 4px;
                padding: 5px;
            }
        """)
        recipient_layout.addWidget(self.recipient_input)
        form_layout.addLayout(recipient_layout)
        
        # Status
        status_layout = QHBoxLayout()
        status_layout.addWidget(QLabel("Status:"))
        self.status_combo = QComboBox()
        self.status_combo.addItems(["Sent", "Delivered", "Opened", "Replied", "Bounced"])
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
        self.add_button = QPushButton("Add Email")
        self.update_button = QPushButton("Update Email")
        self.delete_button = QPushButton("Delete Email")
        self.clear_button = QPushButton("Clear Form")
        self.refresh_button = QPushButton("Refresh")
        
        # Style buttons
        for button in [self.add_button, self.update_button, self.delete_button, 
                      self.clear_button, self.refresh_button]:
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
        
        self.add_button.clicked.connect(self.add_email)
        self.update_button.clicked.connect(self.update_email)
        self.delete_button.clicked.connect(self.delete_email)
        self.clear_button.clicked.connect(self.clear_form)
        self.refresh_button.clicked.connect(self.refresh_from_gmail)
        
        button_layout.addWidget(self.add_button)
        button_layout.addWidget(self.update_button)
        button_layout.addWidget(self.delete_button)
        button_layout.addWidget(self.clear_button)
        button_layout.addWidget(self.refresh_button)
        button_layout.addStretch()
        
        form_layout.addLayout(button_layout)
        form_group.setLayout(form_layout)
        layout.addWidget(form_group)
        
        # Table for displaying emails
        self.emails_table = QTableWidget()
        self.emails_table.setColumnCount(5)
        self.emails_table.setHorizontalHeaderLabels(["ID", "Subject", "Recipient", "Status", "Notes"])
        self.emails_table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.emails_table.cellClicked.connect(self.load_email_to_form)
        self.emails_table.setStyleSheet("""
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
        layout.addWidget(self.emails_table)
        
        # Load sample data
        self.load_sample_data()
        self.refresh_table()
        
        self.setLayout(layout)
        
    def load_sample_data(self):
        # Sample data for demonstration
        self.emails_data = [
            {
                "id": 1,
                "subject": "Q4 Business Proposal",
                "recipient": "client@company.com",
                "status": "Replied",
                "notes": "Client requested modifications to the proposal"
            },
            {
                "id": 2,
                "subject": "Meeting Confirmation",
                "recipient": "partner@business.com",
                "status": "Opened",
                "notes": "Meeting scheduled for next week"
            },
            {
                "id": 3,
                "subject": "Project Update",
                "recipient": "manager@company.com",
                "status": "Sent",
                "notes": "Weekly project status update"
            }
        ]
        
    def refresh_table(self):
        self.emails_table.setRowCount(len(self.emails_data))
        for row, email in enumerate(self.emails_data):
            self.emails_table.setItem(row, 0, QTableWidgetItem(str(email["id"])))
            self.emails_table.setItem(row, 1, QTableWidgetItem(email["subject"]))
            self.emails_table.setItem(row, 2, QTableWidgetItem(email["recipient"]))
            self.emails_table.setItem(row, 3, QTableWidgetItem(email["status"]))
            self.emails_table.setItem(row, 4, QTableWidgetItem(email["notes"]))
            
        self.emails_table.resizeColumnsToContents()
        
    def add_email(self):
        subject = self.subject_input.text().strip()
        recipient = self.recipient_input.text().strip()
        status = self.status_combo.currentText()
        notes = self.notes_input.toPlainText().strip()
        
        if not subject or not recipient:
            QMessageBox.warning(self, "Input Error", "Subject and Recipient are required fields.")
            return
            
        new_id = max([email["id"] for email in self.emails_data], default=0) + 1
        
        new_email = {
            "id": new_id,
            "subject": subject,
            "recipient": recipient,
            "status": status,
            "notes": notes
        }
        
        self.emails_data.append(new_email)
        self.refresh_table()
        self.clear_form()
        QMessageBox.information(self, "Success", f"Email '{subject}' added successfully!")
        
    def load_email_to_form(self, row, column):
        if row < len(self.emails_data):
            email = self.emails_data[row]
            self.subject_input.setText(email["subject"])
            self.recipient_input.setText(email["recipient"])
            self.status_combo.setCurrentText(email["status"])
            self.notes_input.setPlainText(email["notes"])
            
    def update_email(self):
        selected_rows = self.emails_table.selectionModel().selectedRows()
        if not selected_rows:
            QMessageBox.warning(self, "Selection Error", "Please select an email to update.")
            return
            
        row = selected_rows[0].row()
        email_id = int(self.emails_table.item(row, 0).text())
        
        # Find the email in our data
        email_index = None
        for i, email in enumerate(self.emails_data):
            if email["id"] == email_id:
                email_index = i
                break
                
        if email_index is not None:
            # Update the email data
            self.emails_data[email_index]["subject"] = self.subject_input.text().strip()
            self.emails_data[email_index]["recipient"] = self.recipient_input.text().strip()
            self.emails_data[email_index]["status"] = self.status_combo.currentText()
            self.emails_data[email_index]["notes"] = self.notes_input.toPlainText().strip()
            
            self.refresh_table()
            QMessageBox.information(self, "Success", "Email updated successfully!")
            
    def delete_email(self):
        selected_rows = self.emails_table.selectionModel().selectedRows()
        if not selected_rows:
            QMessageBox.warning(self, "Selection Error", "Please select an email to delete.")
            return
            
        row = selected_rows[0].row()
        email_id = int(self.emails_table.item(row, 0).text())
        email_subject = self.emails_table.item(row, 1).text()
        
        reply = QMessageBox.question(self, "Confirm Delete", 
                                   f"Are you sure you want to delete email '{email_subject}'?",
                                   QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
        
        if reply == QMessageBox.StandardButton.Yes:
            # Remove from data
            self.emails_data = [email for email in self.emails_data if email["id"] != email_id]
            self.refresh_table()
            self.clear_form()
            QMessageBox.information(self, "Success", "Email deleted successfully!")
            
    def clear_form(self):
        self.subject_input.clear()
        self.recipient_input.clear()
        self.status_combo.setCurrentIndex(0)
        self.notes_input.clear()
        self.emails_table.clearSelection()
        
    def refresh_from_gmail(self):
        # In this implementation, this just reloads the sample data
        self.load_sample_data()
        self.refresh_table()
        QMessageBox.information(self, "Refreshed", "Email list refreshed with sample data.")