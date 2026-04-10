from crewai import Task
from config import Config
import os

def load_prompt(filename):
    """Load a prompt from the prompts directory"""
    prompt_path = os.path.join(Config.PROMPTS_DIR, filename)
    with open(prompt_path, 'r') as f:
        return f.read()

def create_phase0_tasks(agents):
    """Create all Phase 0 tasks with detailed prompts"""
    
    tasks = []
    
    # Task 1: Technical Analysis
    technical_analysis_task = Task(
        description=load_prompt("01_technical_analysis.md"),
        expected_output="""A comprehensive technical analysis document including:
        
        1. **WebSocket vs Webhook Decision**
           - Comparison matrix with pros/cons
           - Recommendation with justification
           - Implementation considerations
        
        2. **Resource Allocation Plan**
           - Memory breakdown (Node, MySQL, Redis, Discord bot)
           - CPU allocation strategy
           - Disk I/O considerations
           - Scaling triggers (when to upgrade)
        
        3. **Feature Feasibility Analysis**
           - Which features are safe with 4GB RAM
           - Which features may need scaling back
           - Alternative implementations for resource-heavy features
        
        Format: Markdown document with clear sections and decision matrices.""",
        
        agent=agents['architect'],
        output_file=os.path.join(Config.PHASE0_OUTPUT, "technical_analysis.md")
    )
    tasks.append(technical_analysis_task)
    
    # Task 2: System Architecture
    system_architecture_task = Task(
        description=load_prompt("02_system_architecture.md"),
        expected_output="""A complete system architecture document including:
        
        1. **Service Architecture Diagram** (Mermaid format)
           - All system components (Node.js, MySQL, Redis, Discord bot)
           - Service boundaries and responsibilities
           - Data flow between components
        
        2. **API Layer Design**
           - REST API structure
           - WebSocket/Webhook integration
           - Discord bot API consumption pattern
        
        3. **Data Flow Diagrams**
           - User authentication flow
           - SRB create/update flow
           - Discord bot command → website database flow
           - Real-time sync flow (website change → Discord update)
        
        4. **Component Responsibilities**
           - What each service owns
           - Communication patterns
           - Shared state management
        
        Format: Markdown with Mermaid diagrams and detailed explanations.""",
        
        agent=agents['architect'],
        context=[technical_analysis_task],
        output_file=os.path.join(Config.PHASE0_OUTPUT, "architecture.md")
    )
    tasks.append(system_architecture_task)
    
    # Task 3: Database Schema
    database_schema_task = Task(
        description=load_prompt("03_database_schema.md"),
        expected_output="""A production-ready database schema including:
        
        1. **Complete SQL Schema**
           - All CREATE TABLE statements
           - Primary keys, foreign keys, constraints
           - Indexes for performance
           - Comments explaining design decisions
        
        2. **Entity-Relationship Diagram** (Mermaid ERD)
           - All tables and relationships
           - Cardinality (1:1, 1:N, N:M)
           - Key fields highlighted
        
        3. **Index Strategy**
           - Which columns to index and why
           - Composite indexes for complex queries
           - Performance considerations
        
        4. **Migration Plan**
           - Initial schema creation script
           - Seed data for testing
           - Future migration strategy
        
        5. **Sample Queries**
           - Common query patterns (get member SRB, list LOAs, etc.)
           - Expected performance metrics
        
        Format: SQL file + Markdown documentation with ERD.""",
        
        agent=agents['database'],
        context=[system_architecture_task],
        output_file=os.path.join(Config.PHASE0_OUTPUT, "database_schema.sql")
    )
    tasks.append(database_schema_task)
    
    # Task 4: API Specification
    api_specification_task = Task(
        description=load_prompt("04_api_specification.md"),
        expected_output="""A complete OpenAPI 3.0 specification including:
        
        1. **OpenAPI YAML File**
           - All endpoints (paths, methods)
           - Request/response schemas
           - Authentication requirements
           - Error responses
        
        2. **Endpoint List with Details**
           - Authentication endpoints
           - SRB management endpoints
           - LOA endpoints
           - Ticket endpoints
           - Application endpoints
           - Survey endpoints
           - Panel management endpoints
           - Admin endpoints
        
        3. **Authentication Strategy**
           - JWT token structure
           - Refresh token flow
           - Permission checking approach
        
        4. **Rate Limiting Rules**
           - Per-endpoint limits
           - User vs. bot limits
           - Burst allowances
        
        5. **Error Handling Standards**
           - Error response format
           - HTTP status code usage
           - Error codes and messages
        
        Format: OpenAPI YAML + Markdown documentation.""",
        
        agent=agents['backend'],
        context=[system_architecture_task, database_schema_task],
        output_file=os.path.join(Config.PHASE0_OUTPUT, "api_spec.yaml")
    )
    tasks.append(api_specification_task)
    
    # Task 5: Security Plan
    security_plan_task = Task(
        description=load_prompt("05_security_plan.md"),
        expected_output="""A comprehensive security plan including:
        
        1. **Authentication Flow Diagrams**
           - Login flow (username/password)
           - Password reset flow
           - 2FA flow (optional)
           - Discord account linking flow
        
        2. **Permission Matrix**
           - Roles (Super Admin, Battalion S1, Company Clerk, etc.)
           - Permissions (view SRB, edit SRB, approve LOA, etc.)
           - Scope rules (own company, battalion-wide)
           - Field-level permissions (which SRB fields each role can see/edit)
        
        3. **Authorization Middleware Design**
           - How permission checks work
           - Where checks happen (middleware, service layer)
           - Caching strategy for permissions
        
        4. **Security Best Practices Checklist**
           - SQL injection prevention (parameterized queries)
           - XSS prevention (input sanitization)
           - CSRF protection (tokens)
           - Rate limiting (prevent brute force)
           - Secure password storage (bcrypt)
           - Session security (httpOnly, secure cookies)
        
        5. **Threat Model**
           - Potential attack vectors
           - Mitigations for each threat
           - Security monitoring approach
        
        6. **Audit Logging Strategy**
           - What to log (all sensitive actions)
           - Log format and storage
           - Retention policy
        
        Format: Markdown with diagrams, matrices, and checklists.""",
        
        agent=agents['security'],
        context=[system_architecture_task, api_specification_task],
        output_file=os.path.join(Config.PHASE0_OUTPUT, "security_plan.md")
    )
    tasks.append(security_plan_task)
    
    return tasks