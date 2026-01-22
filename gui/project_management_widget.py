from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QTableWidget, QTableWidgetItem,
    QLineEdit, QTextEdit, QGroupBox, QLabel, QComboBox, QMessageBox, QProgressBar,
    QGridLayout, QSpinBox
)
from PyQt6.QtCore import Qt


class ProjectManagementWidget(QWidget):
    def __init__(self):
        super().__init__()
        self.projects_data = []  # In a real app, this would come from a database
        self.init_ui()
        
    def init_ui(self):
        layout = QVBoxLayout()
        layout.setSpacing(10)
        
        # Title
        title = QLabel("Project Management")
        title.setStyleSheet("font-size: 18px; font-weight: bold; margin: 10px; color: #e0e0e0;")
        layout.addWidget(title)
        
        # Form for adding/editing projects
        form_group = QGroupBox("Project Details")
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
        name_layout.addWidget(QLabel("Project Name:"))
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
        
        # Client
        client_layout = QHBoxLayout()
        client_layout.addWidget(QLabel("Client:"))
        self.client_input = QLineEdit()
        self.client_input.setStyleSheet("""
            QLineEdit {
                background-color: #333333;
                color: #e0e0e0;
                border: 1px solid #555555;
                border-radius: 4px;
                padding: 5px;
            }
        """)
        client_layout.addWidget(self.client_input)
        form_layout.addLayout(client_layout)
        
        # Status
        status_layout = QHBoxLayout()
        status_layout.addWidget(QLabel("Status:"))
        self.status_combo = QComboBox()
        self.status_combo.addItems(["Planning", "In Progress", "On Hold", "Completed", "Cancelled"])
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
        
        # Progress
        progress_layout = QHBoxLayout()
        progress_layout.addWidget(QLabel("Progress:"))
        self.progress_input = QProgressBar()
        self.progress_input.setValue(0)
        self.progress_input.setStyleSheet("""
            QProgressBar {
                border: 1px solid #555555;
                border-radius: 4px;
                background-color: #333333;
                color: #e0e0e0;
            }
            QProgressBar::chunk {
                background-color: #3d6ec9;
            }
        """)
        # For demo purposes, we'll use a combo box to select progress
        self.progress_combo = QComboBox()
        self.progress_combo.addItems([str(i) for i in range(0, 101, 10)])
        self.progress_combo.setCurrentText("0")
        self.progress_combo.setStyleSheet("""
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
        progress_layout.addWidget(self.progress_combo)
        form_layout.addLayout(progress_layout)
        
        # Export Value
        export_layout = QHBoxLayout()
        export_layout.addWidget(QLabel("Export Value (USD):"))
        self.export_value_input = QSpinBox()
        self.export_value_input.setRange(0, 1000000000)  # Up to 1 billion
        self.export_value_input.setSuffix(" $")
        self.export_value_input.setGroupSeparatorShown(True)
        self.export_value_input.setStyleSheet("""
            QSpinBox {
                background-color: #333333;
                color: #e0e0e0;
                border: 1px solid #555555;
                border-radius: 4px;
                padding: 5px;
            }
        """)
        export_layout.addWidget(self.export_value_input)
        form_layout.addLayout(export_layout)
        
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
        self.add_button = QPushButton("Add Project")
        self.update_button = QPushButton("Update Project")
        self.delete_button = QPushButton("Delete Project")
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
        
        self.add_button.clicked.connect(self.add_project)
        self.update_button.clicked.connect(self.update_project)
        self.delete_button.clicked.connect(self.delete_project)
        self.clear_button.clicked.connect(self.clear_form)
        
        button_layout.addWidget(self.add_button)
        button_layout.addWidget(self.update_button)
        button_layout.addWidget(self.delete_button)
        button_layout.addWidget(self.clear_button)
        button_layout.addStretch()
        
        form_layout.addLayout(button_layout)
        form_group.setLayout(form_layout)
        layout.addWidget(form_group)
        
        # Table for displaying projects
        self.projects_table = QTableWidget()
        self.projects_table.setColumnCount(6)
        self.projects_table.setHorizontalHeaderLabels(["ID", "Project Name", "Client", "Status", "Progress", "Description"])
        self.projects_table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.projects_table.cellClicked.connect(self.load_project_to_form)
        self.projects_table.setStyleSheet("""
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
        layout.addWidget(self.projects_table)
        
        # Load sample data
        self.load_sample_data()
        self.refresh_table()
        
        self.setLayout(layout)
        
    def load_sample_data(self):
        # Sample data for demonstration with export values
        self.projects_data = [
            {
                "id": 1,
                "name": "Textile Export to USA",
                "client": "USA",
                "status": "In Progress",
                "progress": 60,
                "export_value": 5000000,
                "description": "Export of cotton textiles to major US retailers"
            },
            {
                "id": 2,
                "name": "Engineering Goods to Germany",
                "client": "Germany",
                "status": "Planning",
                "progress": 10,
                "export_value": 3000000,
                "description": "Manufacturing and export of industrial equipment"
            },
            {
                "id": 3,
                "name": "Sports Goods to UK",
                "client": "UK",
                "status": "Completed",
                "progress": 100,
                "export_value": 2500000,
                "description": "Supply contract for football manufacturing"
            }
        ]
        
    def refresh_table(self):
        self.projects_table.setRowCount(len(self.projects_data))
        for row, project in enumerate(self.projects_data):
            self.projects_table.setItem(row, 0, QTableWidgetItem(str(project["id"])))
            self.projects_table.setItem(row, 1, QTableWidgetItem(project["name"]))
            self.projects_table.setItem(row, 2, QTableWidgetItem(project["client"]))
            self.projects_table.setItem(row, 3, QTableWidgetItem(project["status"]))
            
            # Progress cell with text representation
            progress_item = QTableWidgetItem(f"{project['progress']}%")
            self.projects_table.setItem(row, 4, progress_item)
            
            # Export value formatted with commas
            export_value_text = f"${project['export_value']:,}"
            self.projects_table.setItem(row, 5, QTableWidgetItem(export_value_text))
            
            self.projects_table.setItem(row, 6, QTableWidgetItem(project["description"]))
            
        self.projects_table.resizeColumnsToContents()
        
    def add_project(self):
        name = self.name_input.text().strip()
        client = self.client_input.text().strip()
        status = self.status_combo.currentText()
        progress = int(self.progress_combo.currentText())
        export_value = self.export_value_input.value()
        description = self.desc_input.toPlainText().strip()
        
        if not name:
            QMessageBox.warning(self, "Input Error", "Project Name is a required field.")
            return
            
        new_id = max([project["id"] for project in self.projects_data], default=0) + 1
        
        new_project = {
            "id": new_id,
            "name": name,
            "client": client,
            "status": status,
            "progress": progress,
            "export_value": export_value,
            "description": description
        }
        
        self.projects_data.append(new_project)
        self.refresh_table()
        self.clear_form()
        QMessageBox.information(self, "Success", f"Project '{name}' added successfully!")
        
    def load_project_to_form(self, row, column):
        if row < len(self.projects_data):
            project = self.projects_data[row]
            self.name_input.setText(project["name"])
            self.client_input.setText(project["client"])
            self.status_combo.setCurrentText(project["status"])
            self.progress_combo.setCurrentText(str(project["progress"]))
            self.export_value_input.setValue(project["export_value"])
            self.desc_input.setPlainText(project["description"])
            
    def update_project(self):
        selected_rows = self.projects_table.selectionModel().selectedRows()
        if not selected_rows:
            QMessageBox.warning(self, "Selection Error", "Please select a project to update.")
            return
            
        row = selected_rows[0].row()
        project_id = int(self.projects_table.item(row, 0).text())
        
        # Find the project in our data
        project_index = None
        for i, project in enumerate(self.projects_data):
            if project["id"] == project_id:
                project_index = i
                break
                
        if project_index is not None:
            # Update the project data
            self.projects_data[project_index]["name"] = self.name_input.text().strip()
            self.projects_data[project_index]["client"] = self.client_input.text().strip()
            self.projects_data[project_index]["status"] = self.status_combo.currentText()
            self.projects_data[project_index]["progress"] = int(self.progress_combo.currentText())
            self.projects_data[project_index]["export_value"] = self.export_value_input.value()
            self.projects_data[project_index]["description"] = self.desc_input.toPlainText().strip()
            
            self.refresh_table()
            QMessageBox.information(self, "Success", "Project updated successfully!")
            
    def delete_project(self):
        selected_rows = self.projects_table.selectionModel().selectedRows()
        if not selected_rows:
            QMessageBox.warning(self, "Selection Error", "Please select a project to delete.")
            return
            
        row = selected_rows[0].row()
        project_id = int(self.projects_table.item(row, 0).text())
        project_name = self.projects_table.item(row, 1).text()
        
        reply = QMessageBox.question(self, "Confirm Delete", 
                                   f"Are you sure you want to delete project '{project_name}'?",
                                   QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
        
        if reply == QMessageBox.StandardButton.Yes:
            # Remove from data
            self.projects_data = [project for project in self.projects_data if project["id"] != project_id]
            self.refresh_table()
            self.clear_form()
            QMessageBox.information(self, "Success", "Project deleted successfully!")
            
    def clear_form(self):
        self.name_input.clear()
        self.client_input.clear()
        self.status_combo.setCurrentIndex(0)
        self.progress_combo.setCurrentIndex(0)
        self.export_value_input.setValue(0)
        self.desc_input.clear()
        self.projects_table.clearSelection()