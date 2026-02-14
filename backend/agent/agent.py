from typing import Tuple

from agno.agent import Agent
from agno.db.mongo import MongoDb
from agno.models.ollama import Ollama
from agno.tools.duckduckgo import DuckDuckGoTools


def agent_no_tools(db: MongoDb, LLM: Tuple, AGNO: dict):
    agent = Agent(
        id="chatbot-local-basic",
        model=Ollama(id=LLM[0], keep_alive=LLM[1], options=LLM[2], host=LLM[3]),
        description="You are an Agent who answers the questions asked by the user.",
        instructions="""
        1. Respond in English concisely.
        2. If you don’t know the answer, search the internet using your tool.
        3. And always give web sources if you use it to awser.
        4. If one or more LaTeX formulas are generated in the response: Wrapping ALL of them in "$" or "$$" (the "$$" must be on their own lines).
        """,
        markdown=True,
        db=db,
        add_history_to_context=True,
        num_history_runs=AGNO["MAX_HISTORY_MESSAGE"],
        retries=AGNO["RETRIES"],
        debug_mode=False,
        telemetry=False,
    )
    return agent


# def agent_with_tools():


def agent_chatbot_tool():
    MODEL_LLM, OLLAMA_CONFIG, OPTION_LLM, URL_OLLAMA = get_config_ollama_llm(indice=0)
    agent = Agent(
        id="chatbot-local-tool",
        model=Ollama(
            id=MODEL_LLM, host=URL_OLLAMA, keep_alive=OLLAMA_CONFIG, options=OPTION_LLM
        ),
        description="You are an Agent who answers the questions asked by the user.",
        instructions="""
        1. Respond in English concisely.
        2. If you don’t know the answer, search the internet using your tool.
        3. And always give web sources if you use it to awser.
        4. If one or more LaTeX formulas are generated in the response: Wrapping ALL of them in "$" or "$$" (the "$$" must be on their own lines).
        """,
        tools=[DuckDuckGoTools()],
        markdown=True,
        db=db_user,
        add_history_to_context=True,
        num_history_runs=5,
        retries=1,
        debug_mode=False,
        telemetry=False,
    )
    return agent


def agent_chatbot():
    MODEL_LLM, OLLAMA_CONFIG, OPTION_LLM, URL_OLLAMA = get_config_ollama_llm(indice=1)
    agent = Agent(
        id="chatbot-local",
        model=Ollama(
            id=MODEL_LLM, host=URL_OLLAMA, keep_alive=OLLAMA_CONFIG, options=OPTION_LLM
        ),
        description="You are an Agent who answers the questions asked by the user.",
        instructions="""
        1. Respond in English concisely.
        2. If one or more LaTeX formulas are generated in the response: Wrapping ALL of them in "$" or "$$" (the "$$" must be on their own lines).
        """,
        markdown=True,
        db=db_user,
        add_history_to_context=True,
        num_history_runs=5,
        retries=1,
        debug_mode=False,
        telemetry=False,
    )
    return agent


def agent_chatbot_code():
    MODEL_LLM, OLLAMA_CONFIG, OPTION_LLM, URL_OLLAMA = get_config_ollama_llm(indice=2)
    agent = Agent(
        id="chatbot-local-vibecode",
        model=Ollama(
            id=MODEL_LLM, host=URL_OLLAMA, keep_alive=OLLAMA_CONFIG, options=OPTION_LLM
        ),
        description="You are an Agent specialized in computer coding and vibecoding.",
        instructions="""
        1. Respond in English concisely.
        2. If one or more LaTeX formulas are generated in the response: Wrapping ALL of them in "$" or "$$" (the "$$" must be on their own lines).
        3. Respond accurately to the user’s request.
        4. If you don’t rewrite the entire code, offer to rewrite it in full for the user.
        5. If feedback, take the user's feedback into full account and analyze what works, what doesn’t, and what is missing from your previous response.
        """,
        markdown=True,
        db=db_user,
        add_history_to_context=True,
        num_history_runs=5,
        retries=1,
        debug_mode=False,
        telemetry=False,
    )
    return agent


def agent_chatbot_mcp(tools: list):
    MODEL_LLM, OLLAMA_CONFIG, OPTION_LLM, URL_OLLAMA = get_config_ollama_llm(indice=0)
    agent = Agent(
        id="chatbot-local-mcp",
        model=Ollama(
            id=MODEL_LLM, host=URL_OLLAMA, keep_alive=OLLAMA_CONFIG, options=OPTION_LLM
        ),
        description="You are an assistant Agent setup with an MCP Airbnb server.",
        instructions="""
        1. Respond in English concisely.
        2. Use MCP for all travel, booking, or destination exploration queries.
        3. Filter results by user preferences (budget, dates, amenities).
        4. Present options clearly—highlight price, location, and key features.
        6. Offer alternatives if no matches are found.
        7. Keep it concise—focus on what matters most to the user.
        """,
        tools=tools,
        markdown=True,
        db=db_user,
        add_history_to_context=True,
        num_history_runs=5,
        retries=1,
        debug_mode=False,
        telemetry=False,
    )
    return agent
