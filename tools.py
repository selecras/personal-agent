from datetime import datetime
import shutil
import asyncio
import json


TOOLS = [
    {
        "type": "function",
        "name": "get_current_time",
        "description": "Получает текущие дату и время сервера",
        "parameters": {
            "type": "object",
            "properties": {},
            "required": [],
            "additionalProperties": False
        },
        "strict": True
    },
    {
        "type": "function",
        "name": "get_disk_usage",
        "description": "Получает информацию о дисковом пространстве",
        "parameters": {
            "type": "object",
            "properties": {
                "path": {
                    "type": "string",
                    "description": "Путь к файловой системе, например /"
                }
            },
            "required": ["path"],
            "additionalProperties": False
        },
        "strict": True
    }
]


def get_current_time() -> str:
    return datetime.now().astimezone().isoformat()


def get_disk_usage(path: str) -> dict:
    usage = shutil.disk_usage(path)
    gib = 1024 ** 3

    return {
        "path": path,
        "total_gib": round(usage.total / gib, 2),
        "used_gib": round(usage.used / gib, 2),
        "free_gib": round(usage.free / gib, 2)
    }


async def execute_tool(name: str, arguments: str) -> str:
    if name not in TOOL_REGISTRY:
        return f"Unknown tool: {name}"

    try:
        args = json.loads(arguments)

        if not isinstance(args, dict):
            raise ValueError("Arguments must be an object")

        func = TOOL_REGISTRY[name]
        result = await asyncio.to_thread(func, **args)

        return json.dumps(result, ensure_ascii=False)

    except (ValueError, TypeError, OSError) as exc:
        return json.dumps({"error": str(exc)}, ensure_ascii=False)


TOOL_REGISTRY = {
    "get_current_time": get_current_time,
    "get_disk_usage": get_disk_usage
}


