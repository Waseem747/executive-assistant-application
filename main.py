#!/usr/bin/env python3
"""
Executive Support Application
A comprehensive tool for executive assistants with AI capabilities,
sales lead management, appointment scheduling, email tracking,
project management, and Gmail integration.
"""

import sys
import os

# Add the project root to the Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from PyQt6.QtWidgets import QApplication
from gui.main_window import MainWindow
from core.application import get_application


def main():
    # Initialize the application core
    app_core = get_application()
    app_core.initialize()
    
    # Create and run the GUI application
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()