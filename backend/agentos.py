from agent.agent import (
    agent,
)
from agno.os import AgentOS
from agno.tools.mcp import MCPTools
from core.db import mongo_db
from utils import file, param

# MCP airbnb server
# mcp_tools_param = MCPTools("npx -y @openbnb/mcp-server-airbnb --ignore-robots-txt")

# Load config.ymal
LLM = param.get_config_ollama_llm(0)
MONGO = param.get_config_mongo()
AGNO = param.get_agent_config("chatbot")
agent_metadata = file.load_agent_from_md("agent/template/agent_basic.md")

# Setup
db_chatbot = mongo_db(MONGO["url"], "chatbot")

# Initialize agents
agent_basic = agent(db_chatbot, LLM, AGNO, agent_metadata)

# Create the AgentOS
agent_os = AgentOS(
    id="agentos-local",
    agents=[agent_basic],
)
app = agent_os.get_app()

if __name__ == "__main__":
    agent_os.serve(app="agentos:app", port=8000)
