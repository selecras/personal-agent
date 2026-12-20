import asyncio
import os
from typing import Self

from openai import AsyncOpenAI
from openai.types.responses import ResponseInputParam, Response, ToolParam
from dotenv import load_dotenv
from tools import *

load_dotenv()

API_KEY = os.getenv("GPT_KEY")
BASE_URL = os.getenv("BASE_URL")
MODEL = "gpt-6.2-sol"


class OpenAIClient:
    def __init__(
            self,
            api_key: str | None = API_KEY,
            model: str = MODEL,
            timeout: int = 120,
            base_url: str | None = BASE_URL
    ) -> None:
        if not api_key:
            raise ValueError("Key not found")

        self.api_key = api_key
        self.model = model
        self.timeout = timeout
        self.base_url = base_url
        self.client: AsyncOpenAI | None = None

    async def __aenter__(self) -> Self:
        if self.client is not None:
            raise RuntimeError("Client already opened")

        self.client = AsyncOpenAI(
            api_key=self.api_key,
            base_url=self.base_url,
            timeout=self.timeout,
            max_retries=0
        )

        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb) -> None:
        if self.client is not None:
            await self.client.close()
            self.client = None

    async def get_response(
            self,
            messages: ResponseInputParam
    ) -> str:
        response = await self.create_response(messages)
        return response.output_text

    async def create_response(
            self,
            messages: ResponseInputParam,
            tools: list[ToolParam] | None = None
    ) -> Response:
        if self.client is None:
            raise RuntimeError("Client is closed")

        async with asyncio.timeout(self.timeout):
            response = await self.client.responses.create(
                model=self.model,
                input=messages,
                tools=tools or [],
                reasoning={"effort": "medium"},
                store=False
            )

        return response