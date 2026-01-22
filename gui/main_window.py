from PyQt6.QtWidgets import (
    QMainWindow, QTreeWidget, QTreeWidgetItem, QVBoxLayout, QWidget, 
    QSplitter, QToolBar, QMessageBox, QStatusBar, QLabel, QStackedWidget,
    QGraphicsDropShadowEffect, QGridLayout, QTextEdit, QFrame, QHBoxLayout,
    QProgressBar, QPushButton
)
from PyQt6.QtCore import Qt, QTimer
from PyQt6.QtGui import QAction, QIcon, QFont, QPainter
from PyQt6.QtCharts import QChart, QChartView, QLineSeries, QValueAxis

from gui.dashboard_widget import DashboardWidget
from gui.lead_management_widget import LeadManagementWidget
from gui.appointment_widget import AppointmentWidget
from gui.email_tracking_widget import EmailTrackingWidget
from gui.project_management_widget import ProjectManagementWidget


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Executive Support Assistant")
        self.setGeometry(100, 100, 1400, 900)
        
        # Set up high contrast theme styling
        self.setup_high_contrast_theme()
        
        self.init_ui()
        
    def setup_high_contrast_theme(self):
        # High contrast theme with blue accents
        self.setStyleSheet("""
            QMainWindow {
                background-color: #0A1128;
            }
            QToolBar {
                background-color: #1C2E4A;
                border: none;
                spacing: 10px;
                padding: 8px;
            }
            QToolBar QToolButton {
                color: #ECEFF1;
                padding: 10px 15px;
                border-radius: 5px;
                background-color: #1C2E4A;
                border: 2px solid #448AFF;
            }
            QToolBar QToolButton:hover {
                background-color: #2A3E5A;
                border: 2px solid #82B1FF;
            }
            QTreeWidget {
                background-color: #1C2E4A;
                color: #ECEFF1;
                border: 2px solid #448AFF;
                border-radius: 5px;
                alternate-background-color: #2A3E5A;
            }
            QTreeWidget::item {
                padding: 10px;
            }
            QTreeWidget::item:selected {
                background-color: #263B5E;
                color: #FFFFFF;
                border-left: 4px solid #448AFF;
            }
            QTreeWidget::item:hover {
                background-color: #2A3E5A;
            }
            QStatusBar {
                background-color: #1C2E4A;
                color: #ECEFF1;
                border-top: 2px solid #448AFF;
            }
            QLabel {
                color: #ECEFF1;
            }
            QTextEdit {
                background-color: #1C2E4A;
                color: #ECEFF1;
                border: 2px solid #448AFF;
                border-radius: 5px;
            }
            QGroupBox {
                color: #82B1FF;
                font-weight: bold;
                border: 2px solid #448AFF;
                border-radius: 8px;
                margin-top: 1ex;
                padding-top: 10px;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 5px 0 5px;
            }
            QPushButton {
                background-color: #448AFF;
                color: white;
                border: none;
                padding: 8px 16px;
                border-radius: 4px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #2979FF;
            }
            QProgressBar {
                border: 2px solid #448AFF;
                border-radius: 5px;
                text-align: center;
                color: #ECEFF1;
                background-color: #1C2E4A;
            }
            QProgressBar::chunk {
                background-color: #448AFF;
                width: 20px;
            }
        """)
        
    def init_ui(self):
        # Create central widget and layout
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout(central_widget)
        main_layout.setSpacing(0)
        main_layout.setContentsMargins(0, 0, 0, 0)
        
        # Create header
        self.create_header(main_layout)
        
        # Create splitter for tree and main content
        splitter = QSplitter(Qt.Orientation.Horizontal)
        main_layout.addWidget(splitter)
        
        # Create navigation tree
        self.nav_tree = QTreeWidget()
        self.nav_tree.setHeaderLabel("Executive Assistant Functions")
        self.nav_tree.setMinimumWidth(250)
        self.nav_tree.setMaximumWidth(300)
        splitter.addWidget(self.nav_tree)
        
        # Create main content area with stacked widgets
        self.stacked_widget = QStackedWidget()
        splitter.addWidget(self.stacked_widget)
        
        # Set splitter ratio
        splitter.setSizes([250, 1150])
        
        # Populate navigation tree
        self.populate_nav_tree()
        
        # Connect tree item selection
        self.nav_tree.itemClicked.connect(self.on_tree_item_clicked)
        
        # Create toolbar
        self.create_toolbar()
        
        # Create status bar
        self.status_bar = QStatusBar()
        self.setStatusBar(self.status_bar)
        self.status_bar.showMessage("Ready")
        
        # Add dashboard as the first widget in the stack
        self.create_dashboard()
        
    def create_header(self, layout):
        header_widget = QWidget()
        header_widget.setStyleSheet("""
            background-color: #1C2E4A; 
            color: #ECEFF1; 
            padding: 15px; 
            border-bottom: 3px solid #448AFF;
            min-height: 70px;
        """)
        header_layout = QGridLayout(header_widget)
        
        # Title with blue accent
        title_label = QLabel("Executive Support Assistant")
        title_font = QFont()
        title_font.setPointSize(18)
        title_font.setBold(True)
        title_label.setFont(title_font)
        title_label.setStyleSheet("color: #82B1FF; padding: 5px;")
        
        # Subtitle
        subtitle_label = QLabel("Comprehensive Executive Management Solution")
        subtitle_label.setStyleSheet("color: #B0BEC5; font-style: italic; padding: 5px;")
        
        header_layout.addWidget(title_label, 0, 0)
        header_layout.addWidget(subtitle_label, 1, 0)
        
        layout.addWidget(header_widget)
        
    def populate_nav_tree(self):
        # Top-level items with icons
        dashboard = QTreeWidgetItem(["Dashboard"])
        dashboard.setIcon(0, QIcon.fromTheme("dashboard"))
        
        sales_lead_mgmt = QTreeWidgetItem(["Sales Lead Management"])
        sales_lead_mgmt.setIcon(0, QIcon.fromTheme("leads"))
        
        appointment_mgmt = QTreeWidgetItem(["Appointment Management"])
        appointment_mgmt.setIcon(0, QIcon.fromTheme("calendar"))
        
        email_tracking = QTreeWidgetItem(["Email Tracking"])
        email_tracking.setIcon(0, QIcon.fromTheme("mail"))
        
        project_mgmt = QTreeWidgetItem(["Project Management"])
        project_mgmt.setIcon(0, QIcon.fromTheme("project"))
        
        ai_assistant = QTreeWidgetItem(["AI Assistant"])
        ai_assistant.setIcon(0, QIcon.fromTheme("ai"))
        
        settings = QTreeWidgetItem(["Settings"])
        settings.setIcon(0, QIcon.fromTheme("settings"))
        
        # Add items to tree
        self.nav_tree.addTopLevelItem(dashboard)
        self.nav_tree.addTopLevelItem(sales_lead_mgmt)
        self.nav_tree.addTopLevelItem(appointment_mgmt)
        self.nav_tree.addTopLevelItem(email_tracking)
        self.nav_tree.addTopLevelItem(project_mgmt)
        self.nav_tree.addTopLevelItem(ai_assistant)
        self.nav_tree.addTopLevelItem(settings)
        
    def create_toolbar(self):
        toolbar = QToolBar("Main Toolbar")
        self.addToolBar(toolbar)
        
        # Dashboard action
        dashboard_action = QAction("Dashboard", self)
        dashboard_action.setStatusTip("View dashboard")
        toolbar.addAction(dashboard_action)
        
        # Leads action
        leads_action = QAction("Leads", self)
        leads_action.setStatusTip("Manage sales leads")
        toolbar.addAction(leads_action)
        
        # Appointments action
        appt_action = QAction("Appointments", self)
        appt_action.setStatusTip("Manage appointments")
        toolbar.addAction(appt_action)
        
        # Email action
        email_action = QAction("Email", self)
        email_action.setStatusTip("Track emails")
        toolbar.addAction(email_action)
        
        # Projects action
        project_action = QAction("Projects", self)
        project_action.setStatusTip("Manage projects")
        toolbar.addAction(project_action)
        
        # AI Assistant action
        ai_action = QAction("AI Assistant", self)
        ai_action.setStatusTip("Access AI assistant")
        toolbar.addAction(ai_action)
        
    def create_dashboard(self):
        # Create dashboard widget with enhanced visuals and metrics
        dashboard_widget = DashboardWidget(main_window=self)
        
        # Add to stacked widget
        self.stacked_widget.addWidget(dashboard_widget)
    
    def on_tree_item_clicked(self, item, column):
        item_text = item.text(0)
        
        if item_text == "Dashboard":
            # Show dashboard (first widget in stack)
            self.stacked_widget.setCurrentIndex(0)
            self.status_bar.showMessage("Viewing Dashboard")
            
        elif item_text == "Sales Lead Management":
            lead_widget = LeadManagementWidget()
            self.stacked_widget.addWidget(lead_widget)
            self.stacked_widget.setCurrentWidget(lead_widget)
            self.status_bar.showMessage("Managing Sales Leads")
            
        elif item_text == "Appointment Management":
            appt_widget = AppointmentWidget()
            self.stacked_widget.addWidget(appt_widget)
            self.stacked_widget.setCurrentWidget(appt_widget)
            self.status_bar.showMessage("Managing Appointments")
            
        elif item_text == "Email Tracking":
            email_widget = EmailTrackingWidget()
            self.stacked_widget.addWidget(email_widget)
            self.stacked_widget.setCurrentWidget(email_widget)
            self.status_bar.showMessage("Tracking Emails")
            
        elif item_text == "Project Management":
            project_widget = ProjectManagementWidget()
            self.stacked_widget.addWidget(project_widget)
            self.stacked_widget.setCurrentWidget(project_widget)
            self.status_bar.showMessage("Managing Projects")
            
        elif item_text == "AI Assistant":
            # Placeholder for AI Assistant
            placeholder = QLabel("AI Assistant Interface Coming Soon")
            placeholder.setAlignment(Qt.AlignmentFlag.AlignCenter)
            placeholder.setStyleSheet("font-size: 18px; color: #ECEFF1;")
            
            container = QWidget()
            layout = QVBoxLayout(container)
            layout.addWidget(placeholder)
            
            self.stacked_widget.addWidget(container)
            self.stacked_widget.setCurrentWidget(container)
            self.status_bar.showMessage("AI Assistant")
            
        else:
            # For other items, create a simple placeholder
            placeholder = QLabel(f"Content for {item_text} will be displayed here")
            placeholder.setAlignment(Qt.AlignmentFlag.AlignCenter)
            placeholder.setStyleSheet("font-size: 18px; color: #ECEFF1;")
            
            container = QWidget()
            layout = QVBoxLayout(container)
            layout.addWidget(placeholder)
            
            self.stacked_widget.addWidget(container)
            self.stacked_widget.setCurrentWidget(container)
            self.status_bar.showMessage(f"Viewing {item_text}")
    
    # Navigation methods for dashboard
    def nav_to_leads(self):
        self.nav_tree.topLevelItem(1).setSelected(True)
        self.on_tree_item_clicked(self.nav_tree.topLevelItem(1), 0)
    
    def nav_to_appointments(self):
        self.nav_tree.topLevelItem(2).setSelected(True)
        self.on_tree_item_clicked(self.nav_tree.topLevelItem(2), 0)
    
    def nav_to_email(self):
        self.nav_tree.topLevelItem(3).setSelected(True)
        self.on_tree_item_clicked(self.nav_tree.topLevelItem(3), 0)
    
    def nav_to_projects(self):
        self.nav_tree.topLevelItem(4).setSelected(True)
        self.on_tree_item_clicked(self.nav_tree.topLevelItem(4), 0)
    
    def nav_to_ai_assistant(self):
        self.nav_tree.topLevelItem(5).setSelected(True)
        self.on_tree_item_clicked(self.nav_tree.topLevelItem(5), 0)
    
    def nav_to_compose_email(self):
        # Navigate to email tracking section which would have compose functionality
        self.nav_tree.topLevelItem(3).setSelected(True)
        self.on_tree_item_clicked(self.nav_tree.topLevelItem(3), 0)
    
    # Methods for dashboard to get live data
    def get_active_leads_count(self):
        # In a real implementation, this would fetch data from the lead management module
        # For now, returning a more realistic value
        return "19"
    
    def get_upcoming_appts_count(self):
        # In a real implementation, this would fetch data from the appointment management module
        # For now, returning a more realistic value
        return "7"
    
    def get_open_projects_count(self):
        # In a real implementation, this would fetch data from the project management module
        # For now, returning a more realistic value
        return "12"
    
    def get_unread_emails_count(self):
        # In a real implementation, this would fetch data from the email tracking module
        # For now, returning a more realistic value
        return "32"