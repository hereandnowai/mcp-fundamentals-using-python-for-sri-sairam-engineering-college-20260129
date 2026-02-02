from dotenv import load_dotenv
import os
from langchain_cerebras import ChatCerebras
from mcp import StdioServerParameters as Params
import mcp.client.stdio as stdio
from mcp import ClientSession
import asyncio

load_dotenv()

async def run():
    #step 1 - file paths
    server_script = os.path.abspath("mcp-server/main.py")
    python_executable = os.path.abspath(".venv/bin/python")

    #step 2 - initialize the llm
    llm = ChatCerebras(model="gpt-oss-120b")

    #step 3 - launching the parameters
    server_params = Params(command=python_executable,
                          args=[server_script])

    #step 4 - connecting to the server
    async with stdio.stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()

            while True:
                user_query = input("Ask PDF (or exit): ")
                if user_query.lower() in ["exit", "quit"]:
                    break

                try:
                    mcp_response = await session.call_tool("ask_pdf", {"q": user_query})
                    context_text = mcp_response.content[0].text

                    system_prompt = (
                        "You are an assistant to Ruthran Raghavan, Chief AI Scientist at HERE AND NOW AI."
                        f"Use this pdf text to answer about Ruthran Raghavan: {context_text}"
                        "If you have the answer, respond concisely. If not, say you don't know."
                    )

                    ai_response = await llm.ainvoke([("system", system_prompt),
                                                     ("human", user_query)])
                    
                    print(f"Bot: {ai_response.content}\n")
                
                except Exception as error:
                    print(f"An error occurred: {error}\n")

if __name__ == "__main__":
    asyncio.run(run())