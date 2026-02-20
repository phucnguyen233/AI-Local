from typing import AsyncIterator
from agents import SQLiteSession, StreamEvent, RunResultStreaming
from openai.types.responses import ResponseTextDeltaEvent

async def handle_stream_events(session: SQLiteSession, result: RunResultStreaming) -> None:
    async for event in result.stream_events():
        # Stream response to console
        if event.type == "raw_response_event" and isinstance(event.data, ResponseTextDeltaEvent):
            print(event.data.delta, end="", flush=True)

        # Fix tool call output if not string type
        if event.type == "run_item_stream_event" and event.item.type ==  "tool_call_output_item" and not isinstance(event.item.raw_item['output'], str):
                raw = event.item.raw_item
                raw['output'] = raw['output'][0].get('text', str(raw['output']))
                await session.pop_item()
                await session.add_items([raw])
