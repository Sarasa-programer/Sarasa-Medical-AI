import pytest
from src.core.llm_interface import LocalLLM

def test_local_llm_initialization():
    llm = LocalLLM("llama2")
    assert llm.model_name == "llama2"
    assert llm.api_endpoint == "http://localhost:11434"
