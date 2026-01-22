class GmailClient:
    """
    Client for simulating Gmail functionality without authentication
    """
    
    def __init__(self):
        # No authentication required in this simplified version
        pass
        
    def is_available(self):
        """
        Check if the client is available (simulated)
        
        Returns:
            bool: True if available, False otherwise
        """
        return True
        
    def get_recent_emails(self, max_results=10):
        """
        Get recent emails (simulated data)
        
        Args:
            max_results (int): Maximum number of emails to retrieve
            
        Returns:
            list: List of simulated email metadata
        """
        # Return sample data instead of fetching from Gmail
        return [
            {
                "id": "1",
                "subject": "Meeting Tomorrow",
                "from": "boss@company.com",
                "to": "assistant@company.com",
                "date": "2023-12-10",
                "snippet": "Just confirming our meeting scheduled for tomorrow at 10am...",
                "status": "Opened"
            },
            {
                "id": "2",
                "subject": "Client Proposal Review",
                "from": "client@external.com",
                "to": "assistant@company.com",
                "date": "2023-12-09",
                "snippet": "Thanks for sending over the proposal. I have a few questions...",
                "status": "Replied"
            },
            {
                "id": "3",
                "subject": "Project Update",
                "from": "colleague@company.com",
                "to": "assistant@company.com",
                "date": "2023-12-08",
                "snippet": "The project is progressing well. Here's the latest update...",
                "status": "Sent"
            }
        ]
            
    def send_email(self, to, subject, body):
        """
        Simulate sending an email
        
        Args:
            to (str): Recipient email address
            subject (str): Email subject
            body (str): Email body
            
        Returns:
            dict: Simulated response
        """
        # Simulate sending an email without actually sending it
        print(f"Simulating email send to {to} with subject '{subject}'")
        return {"success": True, "message": "Email sent successfully (simulated)"}
            
    def get_email_status(self, message_id):
        """
        Get status information for a specific email (simulated)
        
        Args:
            message_id (str): ID of the email message
            
        Returns:
            dict: Simulated email status information
        """
        # Return simulated status information
        return {
            "id": message_id,
            "status": "Delivered",
            "timestamp": "2023-12-10 14:30:00"
        }


# Example usage functions
def create_gmail_client():
    """
    Factory function to create a Gmail client
    
    Returns:
        GmailClient: Gmail client instance
    """
    client = GmailClient()
    return client


def extract_email_addresses(email_string):
    """
    Extract clean email addresses from a string that may contain names
    
    Args:
        email_string (str): String containing email addresses
        
    Returns:
        list: List of clean email addresses
    """
    import re
    
    # Regular expression to match email addresses
    email_pattern = r'[\w\.-]+@[\w\.-]+\.\w+'
    emails = re.findall(email_pattern, email_string)
    
    return emails