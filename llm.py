import asyncio
import os

import aiohttp
from dotenv import load_dotenv

load_dotenv()

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")

if not OPENROUTER_API_KEY:
    raise ValueError("Key not found")

URL = "https://openrouter.ai/api/v1/chat/completions"
MODEL = "~deepseek/deepseek-v4-flash-latest"


async def get_response(messages: list[dict[str, str]]) -> str:
    payload = {"model": MODEL, "messages": messages}
    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json"
    }
    async with aiohttp.ClientSession(
            timeout=aiohttp.ClientTimeout(total=120),
            headers=headers,
            raise_for_status=True
    ) as session:
        async with session.post(url=URL, json=payload) as response:
            data = await response.json()

    resp = data["choices"][0]["message"]["content"]
    if not isinstance(resp, str):
        raise ValueError("Response is not string type")

    return resp


if __name__ == "__main__":
    messages = [{"role": "user",
                 "content": "Hello there! How are you this beautiful day?"}]
    try:
        response = asyncio.run(get_response(messages))
        print(response)
    except Exception as e:
        print(e)