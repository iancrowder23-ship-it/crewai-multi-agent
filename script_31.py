import os

# Prevent OpenAI from being used
os.environ["OPENAI_API_KEY"] = "sk-not-used"
os.environ["OPENAI_API_BASE"] = ""