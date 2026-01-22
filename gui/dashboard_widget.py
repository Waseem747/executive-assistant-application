from typing import Optional, Callable
from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QFrame, QLabel, QGridLayout,
    QProgressBar, QPushButton, QGroupBox, QTextEdit, QListWidget, QListWidgetItem
)
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QFont


class DashboardWidget(QWidget):
    # Signal to notify main window to navigate to different sections
    navigate_signal = pyqtSignal(str)

    def __init__(self, main_window=None):
        super().__init__()
        self.main_window = main_window
        self.init_ui()
        
    def init_ui(self):
        layout = QVBoxLayout(self)
        
        # Dashboard title
        title = QLabel("Executive Assistant Dashboard")
        title_font = QFont()
        title_font.setPointSize(22)
        title_font.setBold(True)
        title.setFont(title_font)
        title.setStyleSheet("color: #82B1FF; margin: 20px; padding: 10px; border-bottom: 3px solid #448AFF;")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(title)
        
        # Create main dashboard content
        content_widget = QWidget()
        content_layout = QVBoxLayout(content_widget)
        
        # Summary cards row
        summary_row = self.create_summary_cards()
        content_layout.addLayout(summary_row)
        
        # Charts section
        charts_section = self.create_charts_section()
        content_layout.addLayout(charts_section)
        
        # Quick actions and recent items
        bottom_section = self.create_bottom_section()
        content_layout.addLayout(bottom_section)
        
        content_layout.addStretch()
        layout.addWidget(content_widget)
        
    def create_summary_cards(self):
        # Create a horizontal layout for summary cards
        h_layout = QHBoxLayout()
        
        # Card 1: Active Leads
        leads_card = self.create_summary_card("Active Leads", self.get_active_leads_count(), "#448AFF", "👥")
        h_layout.addWidget(leads_card)
        
        # Card 2: Upcoming Appointments
        appts_card = self.create_summary_card("Upcoming Appointments", self.get_upcoming_appts_count(), "#00BCD4", "📅")
        h_layout.addWidget(appts_card)
        
        # Card 3: Open Projects
        projects_card = self.create_summary_card("Open Projects", self.get_open_projects_count(), "#00C853", "📊")
        h_layout.addWidget(projects_card)
        
        # Card 4: Unread Emails
        emails_card = self.create_summary_card("Unread Emails", self.get_unread_emails_count(), "#FF4081", "📧")
        h_layout.addWidget(emails_card)
        
        h_layout.addStretch()
        return h_layout
    
    def get_active_leads_count(self):
        # Get data from main window
        if self.main_window:
            return self.main_window.get_active_leads_count()
        else:
            return "0"
    
    def get_upcoming_appts_count(self):
        # Get data from main window
        if self.main_window:
            return self.main_window.get_upcoming_appts_count()
        else:
            return "0"
    
    def get_open_projects_count(self):
        # Get data from main window
        if self.main_window:
            return self.main_window.get_open_projects_count()
        else:
            return "0"
    
    def get_unread_emails_count(self):
        # Get data from main window
        if self.main_window:
            return self.main_window.get_unread_emails_count()
        else:
            return "0"
    
    def create_summary_card(self, title, value, color, icon):
        card = QFrame()
        card.setStyleSheet(f"""
            QFrame {{
                background-color: #0F1C2E;
                border: 3px solid {color};
                border-radius: 12px;
                padding: 15px;
            }}
            QFrame:hover {{
                background-color: #1A2A3F;
                border: 3px solid {color};
            }}
        """)
        
        layout = QVBoxLayout(card)
        
        # Icon and title
        top_layout = QHBoxLayout()
        icon_label = QLabel(icon)
        icon_label.setStyleSheet(f"font-size: 28px; color: {color};")
        top_layout.addWidget(icon_label)
        
        title_label = QLabel(title)
        title_label.setStyleSheet(f"color: {color}; font-size: 16px; font-weight: bold;")
        top_layout.addWidget(title_label)
        top_layout.addStretch()
        
        layout.addLayout(top_layout)
        
        # Value
        value_label = QLabel(value)
        value_font = QFont()
        value_font.setPointSize(32)
        value_font.setBold(True)
        value_label.setFont(value_font)
        value_label.setStyleSheet(f"color: {color}; margin-top: 10px;")
        value_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(value_label)
        
        # Store the title to identify the card when clicked
        card.setProperty("card_type", title.split()[1].lower())  # leads, appointments, projects, emails
        
        # Click event to navigate to corresponding section
        card.mousePressEvent = lambda event, card_type=title.split()[1].lower(): self.card_clicked(card_type)
        
        return card
    
    def card_clicked(self, card_type: str) -> None:
        """Handle click events on summary cards by mapping card type to navigation method."""
        if not self.main_window:
            return
            
        navigation_map = {
            "leads": self.main_window.nav_to_leads,
            "appointments": self.main_window.nav_to_appointments,
            "projects": self.main_window.nav_to_projects,
            "emails": self.main_window.nav_to_email
        }
        
        if card_type in navigation_map:
            navigation_map[card_type]()
    
    def create_charts_section(self):
        # Create a section for charts
        section_layout = QHBoxLayout()
        
        # Left chart - Lead Status Distribution
        left_chart = self.create_status_distribution_chart()
        section_layout.addWidget(left_chart)
        
        # Right chart - Activity Timeline
        right_chart = self.create_activity_timeline_chart()
        section_layout.addWidget(right_chart)
        
        section_layout.addStretch()
        return section_layout
    
    def create_status_distribution_chart(self):
        # Create a group box for lead status distribution
        group_box = QGroupBox("Lead Status Distribution")
        group_box.setStyleSheet("QGroupBox { color: #82B1FF; font-size: 16px; font-weight: bold; }")
        layout = QVBoxLayout(group_box)
        
        # Simple visualization using progress bars
        statuses = [
            ("Hot Leads", 7, "#448AFF"),
            ("Warm Leads", 12, "#29B6F6"),
            ("Cold Leads", 5, "#4FC3F7"),
            ("Converted", 15, "#26C6DA")
        ]
        
        for status, count, color in statuses:
            # Label for status
            status_label = QLabel(f"{status}: {count}")
            status_label.setStyleSheet(f"color: {color}; font-size: 14px;")
            
            # Progress bar to visualize
            progress = QProgressBar()
            progress.setMaximum(30)  # Max leads for scaling
            progress.setValue(count)
            progress.setStyleSheet(f"""
                QProgressBar {{
                    border: 2px solid {color};
                    border-radius: 6px;
                    text-align: center;
                    color: white;
                    background-color: #1A2A3F;
                    height: 20px;
                }}
                QProgressBar::chunk {{
                    background-color: {color};
                    border-radius: 5px;
                }}
            """)
            
            layout.addWidget(status_label)
            layout.addWidget(progress)
        
        return group_box
    
    def create_activity_timeline_chart(self):
        # Create a group box for recent activity
        group_box = QGroupBox("Recent Activity")
        group_box.setStyleSheet("QGroupBox { color: #82B1FF; font-size: 16px; font-weight: bold; }")
        layout = QVBoxLayout(group_box)
        
        # Create a simple timeline
        activities = [
            ("Project Alpha Review", "Today, 10:00 AM", "#448AFF"),
            ("Team Sync Meeting", "Today, 2:00 PM", "#00BCD4"),
            ("Client Demo", "Tomorrow, 9:00 AM", "#00C853"),
            ("Quarterly Planning", "Jan 25", "#FF4081"),
            ("Budget Approval", "Jan 26", "#FFD600")
        ]
        
        for activity, date, color in activities:
            activity_widget = QWidget()
            activity_layout = QHBoxLayout(activity_widget)
            
            # Color indicator
            color_indicator = QLabel("●")
            color_indicator.setStyleSheet(f"color: {color}; font-size: 20px;")
            
            # Activity text
            activity_label = QLabel(activity)
            activity_label.setStyleSheet(f"color: #ECEFF1; font-size: 14px;")
            
            # Date
            date_label = QLabel(date)
            date_label.setStyleSheet(f"color: {color}; font-size: 14px;")
            
            activity_layout.addWidget(color_indicator)
            activity_layout.addWidget(activity_label)
            activity_layout.addStretch()
            activity_layout.addWidget(date_label)
            
            layout.addWidget(activity_widget)
        
        return group_box
    
    def create_bottom_section(self):
        # Create a section for quick actions and recent items
        bottom_layout = QHBoxLayout()
        
        # Left: Recent items
        recent_items = self.create_recent_items()
        bottom_layout.addWidget(recent_items)
        
        # Right: AI Assistant and Compose Email
        ai_section = self.create_ai_assistant_section()
        bottom_layout.addWidget(ai_section)
        
        return bottom_layout
    
    def create_recent_items(self):
        # Create a group box for recent items
        group_box = QGroupBox("Recent Items")
        group_box.setStyleSheet("QGroupBox { color: #82B1FF; font-size: 16px; font-weight: bold; }")
        layout = QVBoxLayout(group_box)
        
        # Create a list for recent items
        list_widget = QListWidget()
        list_widget.setStyleSheet("""
            QListWidget {
                background-color: #1A2A3F;
                color: #ECEFF1;
                border: 2px solid #448AFF;
                border-radius: 8px;
            }
            QListWidget::item {
                padding: 10px;
                border-bottom: 1px solid #2D3748;
            }
            QListWidget::item:selected {
                background-color: #263B5E;
            }
        """)
        
        # Add some sample items
        items = [
            "Project Alpha - Status Update",
            "Lead: TechCorp - Qualified",
            "Meeting Notes - Jan 21",
            "Email: Follow-up with Client",
            "Proposal: New Marketing Strategy"
        ]
        
        for item in items:
            list_item = QListWidgetItem(item)
            list_widget.addItem(list_item)
        
        layout.addWidget(list_widget)
        return group_box
    
    def create_ai_assistant_section(self):
        # Create a group box for AI Assistant and Compose Email
        group_box = QGroupBox("AI Assistant & Email")
        group_box.setStyleSheet("QGroupBox { color: #82B1FF; font-size: 16px; font-weight: bold; }")
        layout = QVBoxLayout(group_box)
        
        # Compose Email button
        compose_btn = QPushButton("Compose Email")
        compose_btn.setStyleSheet("""
            QPushButton {
                background-color: #FF4081;
                color: white;
                border: none;
                padding: 15px;
                border-radius: 8px;
                font-weight: bold;
                font-size: 16px;
            }
            QPushButton:hover {
                background-color: #F50057;
            }
        """)
        compose_btn.clicked.connect(self.compose_email_clicked)
        layout.addWidget(compose_btn)
        
        # AI Assistant info
        ai_info = QLabel("AI Assistant Ready\nAccess intelligent features for:\n• Email composition\n• Summarization\n• Analysis")
        ai_info.setStyleSheet("color: #ECEFF1; padding: 10px; font-size: 14px;")
        ai_info.setWordWrap(True)
        layout.addWidget(ai_info)
        
        # AI Assistant button
        ai_btn = QPushButton("Ask AI Assistant")
        ai_btn.setStyleSheet("""
            QPushButton {
                background-color: #448AFF;
                color: white;
                border: none;
                padding: 15px;
                border-radius: 8px;
                font-weight: bold;
                font-size: 16px;
            }
            QPushButton:hover {
                background-color: #2979FF;
            }
        """)
        ai_btn.clicked.connect(self.ai_assistant_clicked)
        layout.addWidget(ai_btn)
        
        layout.addStretch()
        return group_box
    
    def compose_email_clicked(self) -> None:
        """Handle click event on Compose Email button."""
        if self.main_window and hasattr(self.main_window, "nav_to_compose_email"):
            self.main_window.nav_to_compose_email()
    
    def ai_assistant_clicked(self) -> None:
        """Handle click event on Ask AI Assistant button."""
        if self.main_window and hasattr(self.main_window, "nav_to_ai_assistant"):
            self.main_window.nav_to_ai_assistant()
    
    def handle_quick_action(self, action):
        # This would be connected to the main window
        print(f"Quick action: {action}")