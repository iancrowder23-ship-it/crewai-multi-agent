import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    # API Keys
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
    ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")
    
    # Project Paths
    PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))
    OUTPUTS_DIR = os.path.join(PROJECT_ROOT, "outputs")
    PROMPTS_DIR = os.path.join(PROJECT_ROOT, "prompts")
    
    # Phase 0 Output Directory
    PHASE0_OUTPUT = os.path.join(OUTPUTS_DIR, "phase0")
    
    # Model Configuration
    ARCHITECT_MODEL = "claude-sonnet-4-20250514"
    CODE_MODEL = "gpt-4-turbo"
    
    # Project Specifications
    PROJECT_NAME = "MilSim Unit Management System"
    TARGET_SCALE = "100+ members, Battalion level"
    VPS_SPECS = {
        "ram": "4GB",
        "cpu": "2 vCPU",
        "storage": "80GB SSD"
    }
    
    @classmethod
    def ensure_directories(cls):
        """Create necessary directories if they don't exist"""
        os.makedirs(cls.PHASE0_OUTPUT, exist_ok=True)
        os.makedirs(cls.PROMPTS_DIR, exist_ok=True)

# Ensure directories exist on import
Config.ensure_directories()