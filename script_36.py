def create_phase1_tasks() -> list:
    """
    Create tasks for Phase 1: Core Foundation
    """
    
    spec = load_spec_summary()
    
    # Task 1: Architecture
    architecture_task = Task(
        description=f"""You are creating infrastructure files for a MilSim management system.

USE THE write_code_files TOOL NOW to create these files.

Call the tool with this EXACT content format:

=== FILE: phase1/docker/Dockerfile.api ===
FROM node:18-alpine
WORKDIR /app
COPY package*.json ./
RUN npm ci --only=production
COPY . .
EXPOSE 3000
CMD ["node", "src/index.js"]
=== END FILE ===

=== FILE: phase1/docker/docker-compose.yml ===
version: '3.8'
services:
  api:
    build:
      context: ./api
      dockerfile: ../docker/Dockerfile.api
    ports:
      - "3000:3000"
    environment:
      - NODE_ENV=production
      - DB_HOST=mysql
      - REDIS_HOST=redis
    depends_on:
      - mysql
      - redis
  
  mysql:
    image: mysql:8.0
    environment:
      MYSQL_ROOT_PASSWORD: ${{DB_ROOT_PASSWORD}}
      MYSQL_DATABASE: milsim
    volumes:
      - mysql_data:/var/lib/mysql
    ports:
      - "3306:3306"
  
  redis:
    image: redis:7-alpine
    ports:
      - "6379:6379"

volumes:
  mysql_data:
=== END FILE ===

=== FILE: phase1/config/.env.example ===
# Server
NODE_ENV=development
PORT=3000
API_URL=http://localhost:3000

# Database
DB_HOST=localhost
DB_PORT=3306
DB_NAME=milsim
DB_USER=milsim
DB_PASSWORD=your_password_here
DB_ROOT_PASSWORD=root_password_here

# Redis
REDIS_HOST=localhost
REDIS_PORT=6379

# JWT
JWT_SECRET=your_jwt_secret_here
JWT_EXPIRES_IN=7d

# Discord
DISCORD_TOKEN=your_bot_token
DISCORD_CLIENT_ID=your_client_id
DISCORD_GUILD_ID=your_guild_id

# API Keys
BOT_API_KEY=your_bot_api_key
=== END FILE ===

=== FILE: phase1/package.json ===
{{
  "name": "milsim-management",
  "version": "1.0.0",
  "description": "MilSim Unit Management System",
  "scripts": {{
    "start": "node api/src/index.js",
    "dev": "nodemon api/src/index.js",
    "bot": "node bot/src/index.js",
    "bot:dev": "nodemon bot/src/index.js",
    "migrate": "sequelize db:migrate",
    "seed": "sequelize db:seed:all"
  }},
  "dependencies": {{
    "express": "^4.18.2",
    "sequelize": "^6.35.0",
    "mysql2": "^3.6.0",
    "redis": "^4.6.0",
    "jsonwebtoken": "^9.0.0",
    "bcrypt": "^5.1.0",
    "cors": "^2.8.5",
    "helmet": "^7.0.0",
    "joi": "^17.9.0",
    "dotenv": "^16.3.0",
    "winston": "^3.10.0"
  }},
  "devDependencies": {{
    "nodemon": "^3.0.0",
    "jest": "^29.6.0"
  }}
}}
=== END FILE ===

YOU MUST CALL write_code_files TOOL WITH THE CONTENT ABOVE.
Do not explain. Do not describe. Just call the tool.""",
        agent=create_architect_agent(),
        expected_output="Files created successfully"
    )
    
    return [architecture_task]