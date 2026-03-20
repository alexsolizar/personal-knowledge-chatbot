# LLM Configuration
LLM_CONFIG = {
    "provider": "gpt4all",

    # Default lightweight offline model
    "model_name": "mistral-7b-instruct-v0.1.Q4_0.gguf",

    # Optional: local path if manually downloaded
    "model_path": "./models",

    "max_tokens": 512,
    "temperature": 0.7
}

# Embeddings and Token Configurations
CHUNK_SIZE = 800  # characters
CHUNK_OVERLAP = 100  # characters