# Executive Support Assistant

A comprehensive Python application for executive assistants featuring AI capabilities, sales lead management, appointment scheduling, email tracking, project management, and Gmail integration.

## Features

1. **Modern GUI with Enterprise Tree Structure**
   - PyQt6-based user interface with green theme and Pakistani flag
   - Intuitive navigation with enterprise-style tree structure
   - Dashboard overview of all modules

2. **Sales Lead Management**
   - Track leads with detailed information
   - Manage lead status through the sales pipeline
   - Store notes and communication history

3. **Appointment Management**
   - Schedule and manage appointments
   - Track appointment status
   - View upcoming meetings

4. **Email Tracking with Gmail Integration**
   - Monitor email status (sent, delivered, opened, replied)
   - Integration with Gmail API
   - Track communication with leads and clients

5. **Project Management**
   - Create and manage projects with export value tracking
   - Track project progress
   - Associate projects with countries/clients

7. **AI Assistant Powered by Ollama and Llama 2**
   - Generate personalized sales emails
   - Summarize meeting notes
   - Provide intelligent assistance

## Prerequisites

- Python 3.8 or higher
- Ollama with Llama 2 model (for AI features)
- Gmail API credentials (for email integration)

## Installation

1. Clone or download this repository
2. Install required packages:
   ```
   pip install -r requirements.txt
   ```

3. Install Ollama from [https://ollama.ai](https://ollama.ai)
4. Pull the Llama 2 model:
   ```
   ollama pull llama2
   ```

5. For Gmail integration, follow Google's API setup guide and place your credentials.json file in the project directory

## Usage

Run the application:
```
python main.py
```

## Modules

### Sales Lead Management
Manage your sales pipeline with detailed lead information including contact details, status, and notes.

### Appointment Management
Schedule appointments, track attendees, and manage locations and statuses.

### Email Tracking
Monitor email communications and track their status. Integrates with Gmail for real-time updates.

### Project Management
Organize and track projects with progress indicators, country associations, and export value tracking.

### AI Assistant
Leverage the power of Llama 2 to generate content, summarize information, and provide intelligent assistance.

## Architecture

The application follows a modular architecture:

- `gui/`: User interface components
- `core/`: Main application logic
- `ai_integration/`: Ollama/Llama 2 integration
- `gmail_integration/`: Gmail API integration
- `utils/`: Utility functions

## Future Enhancements

- Database integration for persistent storage
- Advanced reporting and analytics
- Mobile application companion
- Enhanced AI capabilities
- Calendar integration (Google Calendar, Outlook)
- Document generation and management

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is licensed under the MIT License - see the LICENSE file for details.