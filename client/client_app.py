import os
import asyncio
from dotenv import load_dotenv
from mcp.client import Client
from openai import AzureOpenAI
from openai.types.responses import response

load_dotenv()

client = Client()
openai_client = AzureOpenAI(
    api_key = os.getenv("API_KEY"),
    api_version=os.getenv("API_VERSION"),
    azure_endpoint=os.getenv("OPENAI_ENDPOINT")
)

def choose_tool_llm(user_query:str):
    system_prompt = """
You are a router AI. User gives 2 numbers and operator.
Decide which tool to call: add, subtract, multiply, divide.
Respond ONLY with JSON like:
{"tool": "add", "a": 5, "b": 10}
"""
    resp = openai_client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=[
            {"role":"system","content":system_prompt},
            {"role":"user","content":user_query}
        ],
        temperature=0
    )
    import json
    return json.loads(resp.choices[0].message.content)

async def main():
    await client.connect()
    user_query = input("Enter an expression (e.g., 5 + 7): ")
    parsed = choose_tool_llm(user_query)
    tool_name = parsed["tool"]

    print(f"LLM selected tool: {tool_name}")

    tool_args = {k: v for k,v in parsed.items() if k!="tool"}
    result = await client.call_tool(tool_name,tool_args)

    print("Result from MCP tool" , result)

if __name__ == "__main__":
    asyncio.run(main())