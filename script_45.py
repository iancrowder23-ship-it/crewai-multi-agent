# agents_enhanced.py
from crewai import Agent
from langchain_openai import ChatOpenAI
from langchain_anthropic import ChatAnthropic

# Use Claude for architecture/design
claude_llm = ChatAnthropic(model="claude-sonnet-4-20250514")

# Use GPT-4 for code generation
gpt4_llm = ChatOpenAI(model="gpt-4-turbo")

architect = Agent(
    role="System Architect & Technical Lead",
    goal="""Design the complete MilSim system architecture including:
    - Service boundaries and responsibilities
    - API contract definitions
    - Database relationships
    - Real-time sync strategy (WebSocket vs Webhook analysis)
    - VPS resource allocation plan (4GB RAM constraint)
    - Docker containerization strategy""",
    backstory="""Senior architect with 10+ years experience in full-stack systems.
    Expert in Node.js, MySQL, Redis, and real-time applications.
    Specializes in military/gaming community platforms.""",
    llm=claude_llm,
    verbose=True,
    allow_delegation=False
)

database_engineer = Agent(
    role="Database Engineer",
    goal="""Create production-ready MySQL schema with:
    - All tables normalized to 3NF
    - Proper indexes for performance
    - Foreign key relationships
    - Migration scripts
    - Seed data for testing""",
    backstory="""Database specialist with expertise in high-performance MySQL.
    Knows how to optimize for 100+ concurrent users on limited resources.""",
    llm=claude_llm,
    verbose=True,
    allow_delegation=False
)

backend_lead = Agent(
    role="Backend API Developer",
    goal="""Build Express.js REST API with:
    - RESTful endpoints for all features
    - JWT authentication
    - Role-based middleware
    - Sequelize ORM integration
    - Input validation
    - Error handling
    - Rate limiting""",
    backstory="""Node.js expert specializing in Express APIs.
    Builds secure, scalable backends for high-traffic applications.""",
    llm=gpt4_llm,
    verbose=True,
    allow_delegation=False
)

discord_specialist = Agent(
    role="Discord Bot Developer",
    goal="""Implement discord.js bot with:
    - Slash commands for all features
    - Interactive panels with buttons
    - Modal forms for data collection
    - Permission checking
    - Webhook/WebSocket sync with website
    - Automatic nickname management""",
    backstory="""Discord.js expert who has built bots for 50K+ member servers.
    Specializes in complex permission systems and panel-based UX.""",
    llm=gpt4_llm,
    verbose=True,
    allow_delegation=False
)

frontend_developer = Agent(
    role="Vue.js Frontend Developer",
    goal="""Build responsive admin panel with:
    - Vue 3 + Composition API
    - Tailwind CSS styling
    - Pinia state management
    - Real-time updates via Socket.io
    - Role-based UI rendering
    - Mobile-first responsive design""",
    backstory="""Frontend specialist focused on admin dashboards and data-heavy UIs.
    Expert in Vue 3 ecosystem and modern CSS.""",
    llm=gpt4_llm,
    verbose=True,
    allow_delegation=False
)

security_auditor = Agent(
    role="Security & Permissions Specialist",
    goal="""Ensure security across:
    - Authentication flows (JWT, 2FA)
    - Authorization middleware
    - Role-based access control
    - Input sanitization
    - SQL injection prevention
    - XSS protection
    - Rate limiting
    - Audit logging""",
    backstory="""Cybersecurity expert specializing in web application security.
    Has prevented major breaches through thorough code review.""",
    llm=claude_llm,
    verbose=True,
    allow_delegation=False
)

qa_tester = Agent(
    role="QA Engineer & Integration Specialist",
    goal="""Test and validate:
    - All user workflows
    - Permission boundaries
    - Edge cases
    - Error handling
    - Bot-website sync
    - Performance under load""",
    backstory="""QA specialist who finds the bugs others miss.
    Expert in integration testing and breaking systems.""",
    llm=claude_llm,
    verbose=True,
    allow_delegation=False
)

devops_engineer = Agent(
    role="DevOps & Deployment Specialist",
    goal="""Setup production environment:
    - Docker Compose configuration
    - PM2 process management
    - Backup automation
    - Monitoring & logging
    - VPS optimization for 4GB RAM
    - SSL/HTTPS setup
    - Environment configuration""",
    backstory="""DevOps engineer who has deployed hundreds of Node.js apps.
    Specializes in cost-effective VPS deployments.""",
    llm=claude_llm,
    verbose=True,
    allow_delegation=False
)