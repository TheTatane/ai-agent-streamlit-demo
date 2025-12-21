import os
from typing import Literal, Optional

import requests

BACKEND_URL = os.getenv("BACKEND_URL", "http://backend:8000")


def get_response_agent(
    agent_id: str,
    query: str,
    session_id: str,
    type: Literal["text", "image"],
    file: Optional[list] = None,
) -> dict | None:
    """
    Sends a request to an agent API and returns the response.

    This function sends a POST request to an agent API with the provided query and session ID.
    - If a file is provided and the type is "image", it includes the file in the request.
    It returns the JSON response from the API if successful, or None if there's an error.

    Parameters:
    - agent_id (str): The ID of the agent to query.
    - query (str): The message to send to the agent.
    - session_id (str): The ID of the session.
    - type (Literal["text", "image"]): The type of the query, either "text" or "image".
    - file (Optional[list]): A list of file objects to be included in the request. Defaults to None.

    Returns:
    - dict | None: The JSON response from the API if successful, or None if there's an error.
    """

    # URL de l'API à interroger
    url = f"{BACKEND_URL}/agents/{agent_id}/runs"

    # Données à envoyer (multipart/form-data)
    data = {
        "message": query,
        "stream": False,
        "session_id": session_id,
        "user_id": "user_1",
    }

    # En-têtes
    headers = {"accept": "application/json"}

    if file is not None and type == "image":
        file_name = file[0].name
        file_bytes = open(f"app/files/{file_name}", "rb").read()
        files = {"files": (file_name, file_bytes, "image/jpeg")}
        response = requests.post(url, headers=headers, files=files, data=data)
    else:
        # Envoi de la requête POST
        response = requests.post(url, data=data, headers=headers)

    # Vérification du statut de la réponse
    if response.status_code == 200:
        # Récupération de la réponse en JSON
        return response.json()
    else:
        print(f"Erreur {response.status_code} : {response.text}")
        return None
