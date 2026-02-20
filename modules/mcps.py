from agents.mcp import MCPServerStdio, MCPServerStreamableHttp

mslearn = MCPServerStreamableHttp(
    name="Microsoft Learn MCP Server",
    params={
        "url": "https://learn.microsoft.com/api/mcp",
    },
    cache_tools_list=True,
)

pbi = MCPServerStdio(
    name="Power BI MCP Server",
    params={
        "command": "E:\\PowerBIMCP\\extension\\server\\powerbi-modeling-mcp.exe",
        "args": ["--start"]
    },
    cache_tools_list=True,
    client_session_timeout_seconds=120
)