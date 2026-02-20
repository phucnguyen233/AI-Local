import asyncio
import agents

from openai.types.responses import ResponseTextDeltaEvent

# Local modules
from modules.models import get_model, get_model_settings
from modules.events import handle_stream_events
from modules.tools import get_weather
from modules.mcps import mslearn, pbi
from modules.logg import log_session_items

model = get_model("qwen3:1.7b")
session = agents.SQLiteSession("Conversation")

async def main():
    async with pbi as server:
        agent = agents.Agent(
            name=f"Test Agent",
            model=model,
            instructions="You are a helpful assistant. Do not spend too much time reasoning. Use tools when necessary",
            # tools=[get_weather],
            mcp_servers=[server],
            model_settings=get_model_settings(),
        )

        print("Simple Chat Interface")
        print("Type 'bye', 'end' or 'exit' to quit.\n")

        while True:
            user_input = input("🧊 You: ")

            # Exit condition
            if user_input.lower() in ['bye', 'end', 'exit']:
                await log_session_items(session)
                print("Exiting chat. Goodbye!")
                break
            
            # Run the agent with streaming
            try:
                result = agents.Runner.run_streamed(
                    agent,
                    input=user_input,
                    session=session,
                )

                print("🧠 Agent: ", end="", flush=True)
                await handle_stream_events(session, result)
                print("\n")

            except Exception as e:
                await log_session_items(session)
                raise e
            
if __name__ == "__main__":
    asyncio.run(main())