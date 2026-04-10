"""
Direct file generation without CrewAI agent complexity.
Uses Ollama directly to generate code.
"""

import os
import re
from pathlib import Path
from langchain_ollama import ChatOllama

PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))
OUTPUT_DIR = Path(PROJECT_ROOT) / "outputs"

llm = ChatOllama(
    model="codellama:13b",
    base_url="http://localhost:11434",
    temperature=0.3,
    num_ctx=8192,
    num_predict=4096
)

def write_files(content: str, phase: int = 1):
    """Parse content and write files."""
    pattern = r'===\s*FILE:\s*([^\s=]+)\s*===\s*(.*?)\s*===\s*END\s*FILE\s*==='
    matches = re.findall(pattern, content, re.DOTALL)
    
    for file_path, file_content in matches:
        file_path = file_path.strip()
        file_content = file_content.strip()
        
        full_path = OUTPUT_DIR / f"phase{phase}" / file_path
        full_path.parent.mkdir(parents=True, exist_ok=True)
        
        with open(full_path, 'w', encoding='utf-8') as f:
            f.write(file_content)
            if not file_content.endswith('\n'):
                f.write('\n')
        
        print(f"✓ Created: {file_path}")

def generate_architecture():
    """Generate Phase 1 architecture files."""
    prompt = """Generate Docker and configuration files for a Node.js MilSim management system.

Output using this EXACT format (no other text):

=== FILE: docker/Dockerfile.api ===
<complete Dockerfile for Express.js API>
=== END FILE ===

=== FILE: docker/docker-compose.yml ===
<complete docker-compose with api, mysql, redis services>
=== END FILE ===

=== FILE: config/.env.example ===
<complete environment template>
=== END FILE ===

=== FILE: package.json ===
<complete package.json with Express, Sequelize, discord.js dependencies>
=== END FILE ===

=== FILE: api/src/index.js ===
<complete Express entry point>
=== END FILE ===

=== FILE: api/src/app.js ===
<complete Express app setup with middleware>
=== END FILE ===

Generate complete, production-ready files. No explanations."""

    print("Generating architecture files...")
    response = llm.invoke(prompt)
    content = response.content if hasattr(response, 'content') else str(response)
    
    write_files(content, phase=1)

def generate_database():
    """Generate Phase 1 database files."""
    prompt = """Generate MySQL schema and Sequelize models for a MilSim unit management system.

Tables needed: members, ranks, units, srb_records, tickets, ticket_messages, applications, loa_requests, audit_logs, settings

Output using this EXACT format:

=== FILE: database/schema.sql ===
<complete CREATE TABLE statements for all tables>
=== END FILE ===

=== FILE: api/src/models/index.js ===
<Sequelize initialization and associations>
=== END FILE ===

=== FILE: api/src/models/Member.js ===
<complete Sequelize model>
=== END FILE ===

=== FILE: api/src/models/Rank.js ===
<complete Sequelize model>
=== END FILE ===

=== FILE: api/src/models/Unit.js ===
<complete Sequelize model>
=== END FILE ===

=== FILE: api/src/models/Ticket.js ===
<complete Sequelize model>
=== END FILE ===

=== FILE: database/seeds/001_ranks.js ===
<seed file for military ranks E-1 through O-5>
=== END FILE ===

Generate complete files. No explanations."""

    print("Generating database files...")
    response = llm.invoke(prompt)
    content = response.content if hasattr(response, 'content') else str(response)
    
    write_files(content, phase=1)

if __name__ == "__main__":
    print("=== Direct Code Generation ===\n")
    
    generate_architecture()
    print()
    generate_database()
    
    print("\n=== Generation Complete ===")
    print(f"Files written to: {OUTPUT_DIR}/phase1/")