import json
from pathlib import Path
from datetime import datetime
from agents import SQLiteSession

async def log_session_items(session: SQLiteSession, folder_path = Path.cwd(), file_name = None):
    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    file_name = file_name or "log_session"

    with open(folder_path / f"{file_name}_{ts}.json", "w") as f:
        items = await session.get_items()
        f.write(json.dumps(items, indent=2))