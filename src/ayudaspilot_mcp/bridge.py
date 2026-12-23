"""Puente stdio → servidor MCP remoto de AyudasPilot.

Las herramientas viven en el servidor remoto (https://ayudaspilot.com/api/mcp), que consulta
directamente la base de datos de AyudasPilot. Este paquete solo sirve a los clientes que no
admiten servidores remotos (o prefieren lanzarlos como proceso local, p. ej. Claude Desktop
con `uvx`): expone por stdio exactamente las mismas herramientas y prompts reenviando cada
petición al servidor remoto. No guarda nada ni necesita clave.
"""
from __future__ import annotations

import os
from typing import Any

from mcp import Client, types
from mcp.server.lowlevel import Server
from mcp.server.stdio import stdio_server

from . import __version__

DEFAULT_URL = "https://ayudaspilot.com/api/mcp"


def remote_url() -> str:
    return os.environ.get("AYUDASPILOT_MCP_URL", DEFAULT_URL).strip() or DEFAULT_URL


def build_server(remote: Client) -> Server[Any]:
    """Servidor MCP local cuyas peticiones se reenvían tal cual a `remote`."""

    async def list_tools(_ctx, params: types.PaginatedRequestParams | None) -> types.ListToolsResult:
        return await remote.list_tools(cursor=params.cursor if params else None)

    async def call_tool(_ctx, params: types.CallToolRequestParams) -> types.CallToolResult:
        return await remote.call_tool(params.name, params.arguments or {})

    async def list_prompts(_ctx, params: types.PaginatedRequestParams | None) -> types.ListPromptsResult:
        return await remote.list_prompts(cursor=params.cursor if params else None)

    async def get_prompt(_ctx, params: types.GetPromptRequestParams) -> types.GetPromptResult:
        return await remote.get_prompt(params.name, params.arguments)

    info = remote.server_info
    return Server(
        "AyudasPilot",
        version=f"{__version__}+remote-{info.version}" if info and info.version else __version__,
        title=getattr(info, "title", None) or "AyudasPilot: subvenciones y ayudas públicas de España",
        instructions=remote.instructions,
        website_url="https://ayudaspilot.com/mcp",
        on_list_tools=list_tools,
        on_call_tool=call_tool,
        on_list_prompts=list_prompts,
        on_get_prompt=get_prompt,
    )


async def serve_stdio(url: str | None = None) -> None:
    # `mode="legacy"`: handshake initialize clásico, el que admiten todas las versiones del servidor.
    async with Client(url or remote_url(), mode="legacy", validate_tool_results=False) as remote:
        server = build_server(remote)
        async with stdio_server() as (read_stream, write_stream):
            await server.run(read_stream, write_stream, server.create_initialization_options())
