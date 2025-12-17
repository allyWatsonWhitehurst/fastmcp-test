import asyncio
import os
import shutil

from agents import (
    Agent,
    ModelSettings,
    Runner,
    set_default_openai_api,
    set_default_openai_client,
    set_tracing_disabled,
)
from agents.mcp import MCPServer, MCPServerStdio, MCPServerSse
from openai import AsyncOpenAI

from bearer import get_bearer_token

API_KEY = get_bearer_token()
BASE_URL = os.getenv("EXAMPLE_BASE_URL") or ""
MODEL_NAME = os.getenv("EXAMPLE_MODEL_NAME") or ""

if not BASE_URL or not API_KEY or not MODEL_NAME:
    raise ValueError(
        "Please set EXAMPLE_BASE_URL, EXAMPLE_API_KEY, EXAMPLE_MODEL_NAME via env var or code."
    )

client = AsyncOpenAI(
    base_url=BASE_URL,
    api_key=API_KEY,
)
set_default_openai_client(client=client, use_for_tracing=False)
set_default_openai_api("chat_completions")
set_tracing_disabled(disabled=True)

model_settings = ModelSettings(
    temperature=0.7,
    top_p=0.9
)

async def run(mcp_server: MCPServer):

    agent = Agent(
        name="Assistant",
        instructions="You are a helpful assistant who helps users with their tasks efficiently and accurately.",
        model_settings=model_settings,
        mcp_servers=[mcp_server],
    )

    tools_prompt = "What tools do you have access to?"
    haiku_prompt = "Write a haiku about recursion in programming."
    #result = await Runner.run(agent, "what color is the sky?") # Currently broken
    result = await agent.get_mcp_tools()
    return result


async def main():
    async with MCPServerSse(
        name="SSE Python Server",        
        params={
            "url": "http://localhost:8000/server1/sse",
        },
    ) as server:
        result = await run(server)
        print(result)


if __name__ == "__main__":
    if not shutil.which("uv"):
        raise RuntimeError("uv is not installed. Please install it with `pip install uv`.")

    asyncio.run(main())
