import asyncio

from openai_client import OpenAIClient
from agent import run_agent


async def main():
    async with OpenAIClient() as client:
        messages = [
            {
                "role": "user",
                "content": "Сколько сейчас времени на сервере и сколько свободного места на корневом разделе диска в процентах?"
            }
        ]

        response = await run_agent(client, messages)
        print(response)


if __name__ == "__main__":
    asyncio.run(main())