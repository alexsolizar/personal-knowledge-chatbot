from typing import List, Dict, Any, Optional
from abc import ABC, abstractmethod

# GPT4All backend
try:
    from gpt4all import GPT4All
except ImportError:
    GPT4All = None


# =========================
# Base LLM Interface
# =========================
class BaseLLM(ABC):
    @abstractmethod
    def generate(self, prompt: str, **kwargs) -> str:
        pass


# =========================
# GPT4All Implementation
# =========================
class GPT4AllLLM(BaseLLM):
    def __init__(
        self,
        model_name: str = "mistral-7b-instruct-v0.1.Q4_0.gguf",
        model_path: Optional[str] = None,
        max_tokens: int = 512,
        temp: float = 0.7,
    ):
        if GPT4All is None:
            raise ImportError("Please install gpt4all: pip install gpt4all")

        self.model = GPT4All(model_name=model_name, model_path=model_path)
        self.max_tokens = max_tokens
        self.temp = temp

    def generate(self, prompt: str, **kwargs) -> str:
        with self.model.chat_session():
            response = self.model.generate(
                prompt,
                max_tokens=kwargs.get("max_tokens", self.max_tokens),
                temp=kwargs.get("temp", self.temp),
            )
        return response


# =========================
# (Future) Llama.cpp Placeholder
# =========================
class LlamaCppLLM(BaseLLM):
    def __init__(self, model_path: str):
        raise NotImplementedError("Llama.cpp integration not yet implemented")

    def generate(self, prompt: str, **kwargs) -> str:
        raise NotImplementedError


# =========================
# LLM Factory (Config-driven)
# =========================
class LLMFactory:
    @staticmethod
    def create(config: Dict[str, Any]) -> BaseLLM:
        provider = config.get("provider", "gpt4all")

        if provider == "gpt4all":
            return GPT4AllLLM(
                model_name=config.get("model_name"),
                model_path=config.get("model_path"),
                max_tokens=config.get("max_tokens", 512),
                temp=config.get("temperature", 0.7),
            )

        elif provider == "llamacpp":
            return LlamaCppLLM(
                model_path=config.get("model_path")
            )

        else:
            raise ValueError(f"Unsupported LLM provider: {provider}")