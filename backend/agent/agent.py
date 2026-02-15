from typing import Tuple

from agno.agent import Agent
from agno.db.mongo import MongoDb
from agno.models.ollama import Ollama


def agent(db: MongoDb, llm: Tuple, agno: dict, template: dict):
    agent = Agent(
        id=template["id"],
        name=template["name"],
        model=Ollama(id=llm[0], keep_alive=llm[1], options=llm[2], host=llm[3]),
        description=template["description"],
        instructions=template["instructions"],
        tools=template["tools"],
        markdown=True,
        db=db,
        add_history_to_context=True,
        num_history_runs=agno["MAX_HISTORY_MESSAGE"],
        retries=agno["RETRIES"],
        debug_mode=False,
        telemetry=False,
    )
    return agent
