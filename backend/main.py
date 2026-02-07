from agno.os import AgentOS
from agno.tools.mcp import MCPTools
from core.agent import (
    agent_chatbot,
    agent_chatbot_code,
    agent_chatbot_mcp,
    agent_chatbot_tool,
)

# MCP airbnb server
mcp_tools_param = MCPTools("npx -y @openbnb/mcp-server-airbnb --ignore-robots-txt")

# Initialize agents
agent = agent_chatbot()
agent_tool = agent_chatbot_tool()
agent_code = agent_chatbot_code()
agent_mcp = agent_chatbot_mcp([mcp_tools_param])

# Create the AgentOS
agent_os = AgentOS(
    id="agentos-local",
    agents=[agent, agent_tool, agent_code, agent_mcp],
)
app = agent_os.get_app()

if __name__ == "__main__":
    agent_os.serve(app="main:app", port=8000)
