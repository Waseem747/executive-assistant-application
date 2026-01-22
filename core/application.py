from ai_integration.ollama_client import OllamaClient
from gmail_integration.gmail_client import GmailClient


class ExecutiveAssistantApp:
    """
    Main application controller for the Executive Assistant
    """
    
    def __init__(self):
        self.ollama_client = OllamaClient()
        self.gmail_client = GmailClient()
        self.is_ai_available = self.ollama_client.is_available()
        
    def initialize(self):
        """
        Initialize the application components
        """
        # Check AI availability
        if self.is_ai_available:
            print("AI Assistant (Ollama/Llama 2) is available")
        else:
            print("AI Assistant is not available. Please ensure Ollama is running.")
            
        # Gmail is now always available in simulation mode
        print("Email tracking module ready (simulation mode)")
            
    def generate_sales_email(self, lead_info):
        """
        Generate a sales email using AI
        
        Args:
            lead_info (dict): Information about the lead
            
        Returns:
            str: Generated email content
        """
        if not self.is_ai_available:
            return "AI Assistant not available. Please ensure Ollama is running with Llama 2 model."
            
        from ai_integration.ollama_client import generate_sales_email
        return generate_sales_email(self.ollama_client, lead_info)
        
    def summarize_meeting_notes(self, notes):
        """
        Summarize meeting notes using AI
        
        Args:
            notes (str): Raw meeting notes
            
        Returns:
            str: Summarized notes
        """
        if not self.is_ai_available:
            return "AI Assistant not available. Please ensure Ollama is running with Llama 2 model."
            
        from ai_integration.ollama_client import summarize_meeting_notes
        return summarize_meeting_notes(self.ollama_client, notes)
        
    def get_recent_emails(self, count=10):
        """
        Get recent emails from Gmail (simulated)
        
        Args:
            count (int): Number of emails to retrieve
            
        Returns:
            list: Recent emails
        """
        return self.gmail_client.get_recent_emails(count)
        
    def send_email(self, to, subject, body):
        """
        Send an email via Gmail (simulated)
        
        Args:
            to (str): Recipient email address
            subject (str): Email subject
            body (str): Email body
            
        Returns:
            bool: True if successful, False otherwise
        """
        result = self.gmail_client.send_email(to, subject, body)
        return result["success"]


# Global application instance
app_instance = None


def get_application():
    """
    Get the singleton application instance
    
    Returns:
        ExecutiveAssistantApp: The application instance
    """
    global app_instance
    if app_instance is None:
        app_instance = ExecutiveAssistantApp()
    return app_instance