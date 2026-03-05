"""Local LLM Interface for SARASA."""

from typing import Optional

class LocalLLM:
    """Wrapper for local LLM inference (Ollama, vLLM, etc.)."""
    
    def __init__(self, model_name: str, api_endpoint: str = "http://localhost:11434"):
        self.model_name = model_name
        self.api_endpoint = api_endpoint
    
    def infer(self, prompt: str, temperature: float = 0.3) -> str:
        """
        Call local LLM with bounded temperature for clinical accuracy.
        
        Args:
            prompt: Input prompt
            temperature: Temperature for generation (low for clinical use)
        
        Returns:
            Generated response
        """
        raise NotImplementedError("Local LLM inference pending")
