from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QTableWidget, QTableWidgetItem,
    QLineEdit, QTextEdit, QGroupBox, QLabel, QDateTimeEdit, QMessageBox, QComboBox
)
from PyQt6.QtCore import Qt, QDateTime
import json


class AppointmentWidget(QWidget):
    def __init__(self):
        super().__init__()
        self.appointments_data = []  # In a real app, this would come from a database
        self.init_ui()
        
    def init_ui(self):
        layout = QVBoxLayout()
        layout.setSpacing(10)
        
        # Title
        title = QLabel("Appointment Management")
        title.setStyleSheet("font-size: 18px; font-weight: bold; margin: 10px; color: #e0e0e0;")
        layout.addWidget(title)
        
        # Form for adding/editing appointments
        form_group = QGroupBox("Appointment Details")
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
        
        # Date and Time
        datetime_layout = QHBoxLayout()
        datetime_layout.addWidget(QLabel("Date & Time:"))
        self.datetime_input = QDateTimeEdit()
        self.datetime_input.setDateTime(QDateTime.currentDateTime())
        self.datetime_input.setDisplayFormat("yyyy-MM-dd HH:mm")
        self.datetime_input.setStyleSheet("""
            QDateTimeEdit {
                background-color: #333333;
                color: #e0e0e0;
                border: 1px solid #555555;
                border-radius: 4px;
                padding: 5px;
            }
        """)
        datetime_layout.addWidget(self.datetime_input)
        form_layout.addLayout(datetime_layout)
        
        # Attendees
        attendees_layout = QHBoxLayout()
        attendees_layout.addWidget(QLabel("Attendees:"))
        self.attendees_input = QLineEdit()
        self.attendees_input.setPlaceholderText("Comma-separated emails")
        self.attendees_input.setStyleSheet("""
            QLineEdit {
                background-color: #333333;
                color: #e0e0e0;
                border: 1px solid #555555;
                border-radius: 4px;
                padding: 5px;
            }
        """)
        attendees_layout.addWidget(self.attendees_input)
        form_layout.addLayout(attendees_layout)
        
        # Location
        location_layout = QHBoxLayout()
        location_layout.addWidget(QLabel("Location:"))
        self.location_input = QLineEdit()
        self.location_input.setStyleSheet("""
            QLineEdit {
                background-color: #333333;
                color: #e0e0e0;
                border: 1px solid #555555;
                border-radius: 4px;
                padding: 5px;
            }
        """)
        location_layout.addWidget(self.location_input)
        form_layout.addLayout(location_layout)
        
        # Status
        status_layout = QHBoxLayout()
        status_layout.addWidget(QLabel("Status:"))
        self.status_combo = QComboBox()
        self.status_combo.addItems(["Scheduled", "Confirmed", "Cancelled", "Completed", "Rescheduled"])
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
        
        # Description
        desc_layout = QHBoxLayout()
        desc_layout.addWidget(QLabel("Description:"))
        self.desc_input = QTextEdit()
        self.desc_input.setMaximumHeight(100)
        self.desc_input.setStyleSheet("""
            QTextEdit {
                background-color: #333333;
                color: #e0e0e0;
                border: 1px solid #555555;
                border-radius: 4px;
                padding: 5px;
            }
        """)
        desc_layout.addWidget(self.desc_input)
        form_layout.addLayout(desc_layout)
        
        # Buttons
        button_layout = QHBoxLayout()
        self.add_button = QPushButton("Add Appointment")
        self.update_button = QPushButton("Update Appointment")
        self.delete_button = QPushButton("Delete Appointment")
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
        
        self.add_button.clicked.connect(self.add_appointment)
        self.update_button.clicked.connect(self.update_appointment)
        self.delete_button.clicked.connect(self.delete_appointment)
        self.clear_button.clicked.connect(self.clear_form)
        
        button_layout.addWidget(self.add_button)
        button_layout.addWidget(self.update_button)
        button_layout.addWidget(self.delete_button)
        button_layout.addWidget(self.clear_button)
        button_layout.addStretch()
        
        form_layout.addLayout(button_layout)
        form_group.setLayout(form_layout)
        layout.addWidget(form_group)
        
        # Table for displaying appointments
        self.appointments_table = QTableWidget()
        self.appointments_table.setColumnCount(6)
        self.appointments_table.setHorizontalHeaderLabels(["ID", "Subject", "Date & Time", "Attendees", "Location", "Status"])
        self.appointments_table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.appointments_table.cellClicked.connect(self.load_appointment_to_form)
        self.appointments_table.setStyleSheet("""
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
        layout.addWidget(self.appointments_table)
        
        # Load sample data
        self.load_sample_data()
        self.refresh_table()
        
        self.setLayout(layout)
        
    def load_sample_data(self):
        # Sample data for demonstration
        self.appointments_data = [
            {
                "id": 1,
                "subject": "Client Meeting",
                "datetime": "2023-12-15 14:00",
                "attendees": "john@client.com, sarah@ourcompany.com",
                "location": "Conference Room A",
                "status": "Scheduled",
                "description": "Quarterly business review"
            },
            {
                "id": 2,
                "subject": "Team Standup",
                "datetime": "2023-12-10 09:30",
                "attendees": "devteam@ourcompany.com",
                "location": "Online (Zoom)",
                "status": "Completed",
                "description": "Daily standup meeting"
            }
        ]
        
    def refresh_table(self):
        self.appointments_table.setRowCount(len(self.appointments_data))
        for row, appt in enumerate(self.appointments_data):
            self.appointments_table.setItem(row, 0, QTableWidgetItem(str(appt["id"])))
            self.appointments_table.setItem(row, 1, QTableWidgetItem(appt["subject"]))
            self.appointments_table.setItem(row, 2, QTableWidgetItem(appt["datetime"]))
            self.appointments_table.setItem(row, 3, QTableWidgetItem(appt["attendees"]))
            self.appointments_table.setItem(row, 4, QTableWidgetItem(appt["location"]))
            self.appointments_table.setItem(row, 5, QTableWidgetItem(appt["status"]))
            
        self.appointments_table.resizeColumnsToContents()
        
    def add_appointment(self):
        subject = self.subject_input.text().strip()
        datetime_str = self.datetime_input.dateTime().toString("yyyy-MM-dd HH:mm")
        attendees = self.attendees_input.text().strip()
        location = self.location_input.text().strip()
        status = self.status_combo.currentText()
        description = self.desc_input.toPlainText().strip()
        
        if not subject:
            QMessageBox.warning(self, "Input Error", "Subject is a required field.")
            return
            
        new_id = max([appt["id"] for appt in self.appointments_data], default=0) + 1
        
        new_appt = {
            "id": new_id,
            "subject": subject,
            "datetime": datetime_str,
            "attendees": attendees,
            "location": location,
            "status": status,
            "description": description
        }
        
        self.appointments_data.append(new_appt)
        self.refresh_table()
        self.clear_form()
        QMessageBox.information(self, "Success", f"Appointment '{subject}' added successfully!")
        
    def load_appointment_to_form(self, row, column):
        if row < len(self.appointments_data):
            appt = self.appointments_data[row]
            self.subject_input.setText(appt["subject"])
            
            # Parse datetime
            datetime_obj = QDateTime.fromString(appt["datetime"], "yyyy-MM-dd HH:mm")
            if datetime_obj.isValid():
                self.datetime_input.setDateTime(datetime_obj)
                
            self.attendees_input.setText(appt["attendees"])
            self.location_input.setText(appt["location"])
            self.status_combo.setCurrentText(appt["status"])
            self.desc_input.setPlainText(appt["description"])
            
    def update_appointment(self):
        selected_rows = self.appointments_table.selectionModel().selectedRows()
        if not selected_rows:
            QMessageBox.warning(self, "Selection Error", "Please select an appointment to update.")
            return
            
        row = selected_rows[0].row()
        appt_id = int(self.appointments_table.item(row, 0).text())
        
        # Find the appointment in our data
        appt_index = None
        for i, appt in enumerate(self.appointments_data):
            if appt["id"] == appt_id:
                appt_index = i
                break
                
        if appt_index is not None:
            # Update the appointment data
            self.appointments_data[appt_index]["subject"] = self.subject_input.text().strip()
            self.appointments_data[appt_index]["datetime"] = self.datetime_input.dateTime().toString("yyyy-MM-dd HH:mm")
            self.appointments_data[appt_index]["attendees"] = self.attendees_input.text().strip()
            self.appointments_data[appt_index]["location"] = self.location_input.text().strip()
            self.appointments_data[appt_index]["status"] = self.status_combo.currentText()
            self.appointments_data[appt_index]["description"] = self.desc_input.toPlainText().strip()
            
            self.refresh_table()
            QMessageBox.information(self, "Success", "Appointment updated successfully!")
            
    def delete_appointment(self):
        selected_rows = self.appointments_table.selectionModel().selectedRows()
        if not selected_rows:
            QMessageBox.warning(self, "Selection Error", "Please select an appointment to delete.")
            return
            
        row = selected_rows[0].row()
        appt_id = int(self.appointments_table.item(row, 0).text())
        appt_subject = self.appointments_table.item(row, 1).text()
        
        reply = QMessageBox.question(self, "Confirm Delete", 
                                   f"Are you sure you want to delete appointment '{appt_subject}'?",
                                   QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
        
        if reply == QMessageBox.StandardButton.Yes:
            # Remove from data
            self.appointments_data = [appt for appt in self.appointments_data if appt["id"] != appt_id]
            self.refresh_table()
            self.clear_form()
            QMessageBox.information(self, "Success", "Appointment deleted successfully!")
            
    def clear_form(self):
        self.subject_input.clear()
        self.datetime_input.setDateTime(QDateTime.currentDateTime())
        self.attendees_input.clear()
        self.location_input.clear()
        self.status_combo.setCurrentIndex(0)
        self.desc_input.clear()
        self.appointments_table.clearSelection()