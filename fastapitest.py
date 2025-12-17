from fastapi import FastAPI, Request
from starlette.applications import Starlette
from starlette.routing import Mount, Route, Host
from mcp.server import FastMCP
from server1 import mcp1
from server2 import mcp2


app = Starlette(
    routes=[
        Mount('/server1', app=mcp1.sse_app()),
        Mount('/server2', app=mcp2.sse_app())
    ]
)
