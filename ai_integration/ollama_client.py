import requests
import json
from typing import Dict, List, Optional


class OllamaClient:
    """
    Client for interacting with Ollama API running Llama 2 models
    """
    
    def __init__(self, base_url: str = "http://localhost:11434"):
        self.base_url = base_url
        
    def generate_response(self, prompt: str, model: str = "llama2", options: Optional[Dict] = None) -> str:
        """
        Generate a response from the Llama 2 model via Ollama
        
        Args:
            prompt (str): The input prompt for the model
            model (str): The model name (default: llama2)
            options (dict): Additional options for the model
            
        Returns:
            str: Generated response from the model
        """
        url = f"{self.base_url}/api/generate"
        
        payload = {
            "model": model,
            "prompt": prompt,
            "stream": False
        }
        
        if options:
            payload["options"] = options
            
        try:
            response = requests.post(url, json=payload)
            response.raise_for_status()
            
            result = response.json()
            return result.get("response", "")
            
        except requests.exceptions.RequestException as e:
            return f"Error communicating with Ollama: {str(e)}"
        except json.JSONDecodeError as e:
            return f"Error parsing response: {str(e)}"
            
    def list_models(self) -> List[str]:
        """
        List available models in Ollama
        
        Returns:
            List[str]: List of available model names
        """
        url = f"{self.base_url}/api/tags"
        
        try:
            response = requests.get(url)
            response.raise_for_status()
            
            result = response.json()
            models = [model["name"] for model in result.get("models", [])]
            return models
            
        except requests.exceptions.RequestException as e:
            print(f"Error fetching models: {str(e)}")
            return []
            
    def is_available(self) -> bool:
        """
        Check if Ollama service is available
        
        Returns:
            bool: True if service is available, False otherwise
        """
        try:
            response = requests.get(f"{self.base_url}/api/tags", timeout=5)
            return response.status_code == 200
        except requests.exceptions.RequestException:
            return False


# Example usage functions
def generate_sales_email(client: OllamaClient, lead_info: Dict) -> str:
    """
    Generate a personalized sales email for a lead
    
    Args:
        client (OllamaClient): The Ollama client instance
        lead_info (Dict): Information about the lead
        
    Returns:
        str: Generated email content
    """
    prompt = f"""
    Write a professional and engaging sales email to {lead_info.get('name', 'Valued Customer')} 
    from {lead_info.get('company', 'their company')}.
    
    Our company offers premium executive support services that help busy executives 
    streamline their workflow, manage appointments, track communications, and organize projects.
    
    The email should:
    1. Be concise and professional
    2. Highlight benefits relevant to their role
    3. Include a clear call-to-action for a brief introductory call
    4. Be personalized based on the company context
    
    Keep the email under 150 words.
    """
    
    return client.generate_response(prompt)


def summarize_meeting_notes(client: OllamaClient, notes: str) -> str:
    """
    Summarize meeting notes using the AI model
    
    Args:
        client (OllamaClient): The Ollama client instance
        notes (str): Raw meeting notes
        
    Returns:
        str: Summarized notes
    """
    prompt = f"""
    Please summarize the following meeting notes into a concise executive summary:
    
    {notes}
    
    The summary should include:
    1. Key decisions made
    2. Action items with owners (if mentioned)
    3. Next steps
    4. Important deadlines (if any)
    
    Format the summary as bullet points and keep it under 100 words.
    """
    
    return client.generate_response(prompt)