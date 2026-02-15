import os

import frontmatter


def load_agent_from_md(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        post = frontmatter.load(f)

    tools = post.get("tools", [])
    tool_references = []
    if tools is not None:
        for tool_name in tools:
            if tool_name in globals():
                tool_references.append(globals()[tool_name])
            else:
                print(f"Warning: Tool '{tool_name}' not found in globals")

        print(tool_references)

    return {
        "id": post["id"],
        "name": post["name"],
        "description": post["description"],
        "instructions": post["instructions"],
        "tools": tool_references,
    }
