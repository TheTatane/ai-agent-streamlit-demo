from pathlib import Path
from typing import Any, Dict, Tuple

import yaml

YAML_FILE = Path("config.yaml")
"""
Load backend configuration from the config.yaml file.

This code reads the YAML file located at "backend/config.yaml" and loads its contents into the `config_data` variable using the yaml.safe_load method.
"""
with open(YAML_FILE, "r") as f:
    config_data = yaml.safe_load(f)


def get_config_ollama_llm(indice: int) -> Tuple[str, str, Dict[str, Any], str]:
    """
    Retrieves the parameters of a specific model from a list of models from the config.yaml file.

    Args:
        llm_list (list): A list of dictionaries where each dictionary represents a model and contains the keys "name", "keep_alive", and "options".
        indice (int): The index of the model in the list from which to retrieve the parameters.

    Returns:
        tuple: A triplet containing the model name (str), the keep_alive value (str), and the llm options (dict).
    """
    url = config_data["ollama"]["url"]
    llm_list = config_data["ollama"]["llm"]
    name = llm_list[indice]["name"]
    keep_alive = llm_list[indice]["keep_alive"]
    options = llm_list[indice]["options"]
    return name, keep_alive, options, url


def get_config_mongo() -> dict:
    """
    Retrieves the parameters mongodb from the config.yaml file.

    Returns:
        str: The MongoDB configuration parameters.
    """
    return config_data["mongo"]


def get_db_collection_name(db_service: str, key: str) -> str:
    dbs = config_data[db_service]["db"]
    for item in dbs:
        if item["name"] == key:
            return item["collection"]
    return ""


def get_agent_config(key: str) -> dict:
    dbs = config_data["agno"]["agent"]
    for item in dbs:
        if item["name"] == key:
            return item
    return {}
