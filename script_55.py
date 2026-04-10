def create_phase0_tasks(agents):
    """Create all Phase 0 tasks with detailed prompts"""
    
    tasks = []
    
    # Tasks 1-5 remain the same (technical_analysis, system_architecture, 
    # database_schema, api_specification, security_plan)
    
    # ... [previous tasks code] ...
    
    # Task 6: Deployment Guide
    deployment_guide_task = Task(
        description=load_prompt("06_deployment_guide.md"),
        expected_output="""A comprehensive, production-ready deployment guide including:
        
        1. **Prerequisites & VPS Selection**
           - Recommended VPS providers with pricing
           - Minimum specifications validation
           - Required accounts (VPS, domain registrar, Discord)
        
        2. **Initial VPS Setup**
           - SSH access configuration
           - User creation and sudo access
           - Firewall configuration (ufw)
           - Fail2ban installation
           - System updates
        
        3. **Install Required Software**
           - Docker & Docker Compose installation
           - Node.js installation (for local development)
           - Git installation
        
        4. **Application Deployment**
           - Repository cloning
           - Environment variable configuration
           - Docker Compose file walkthrough
           - Building and starting containers
           - Database initialization and migrations
           - First admin account creation
        
        5. **Discord Bot Setup**
           - Bot creation in Discord Developer Portal
           - Bot token configuration
           - Bot permissions and OAuth2 setup
           - Bot invitation to server
        
        6. **Nginx & SSL Configuration**
           - Nginx installation
           - Reverse proxy configuration
           - Domain DNS setup
           - Let's Encrypt SSL certificate
           - Auto-renewal setup
        
        7. **Backup Automation**
           - Automated database backup script
           - Cron job configuration
           - Off-site backup storage (optional)
           - Backup restoration procedure
        
        8. **Monitoring & Logging**
           - PM2 monitoring dashboard
           - Log file locations
           - Log rotation configuration
           - Health check endpoints
           - Optional: Netdata or Grafana setup
        
        9. **Ongoing Maintenance**
           - Application updates procedure
           - Database maintenance
           - Log management
           - Resource monitoring
           - Security updates
        
        10. **Troubleshooting Guide**
            - Common errors and solutions
            - Container restart procedures
            - Database connection issues
            - Discord bot offline issues
            - Performance degradation
        
        11. **Complete Configuration Files**
            - docker-compose.yml
            - nginx.conf
            - .env.example
            - backup.sh
            - PM2 ecosystem.config.js
        
        Format: Markdown document with copy-pasteable commands and configuration files.""",
        
        agent=agents['devops'],
        context=[
            system_architecture_task, 
            database_schema_task, 
            api_specification_task,
            security_plan_task
        ],
        output_file=os.path.join(Config.PHASE0_OUTPUT, "deployment_guide.md")
    )
    tasks.append(deployment_guide_task)
    
    return tasks