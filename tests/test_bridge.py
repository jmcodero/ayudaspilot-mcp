"""El puente reenvía herramientas, errores y prompts del servidor remoto sin alterarlos.

El «remoto» es un MCPServer en memoria con la misma forma que el de AyudasPilot; así el test
no depende de la red."""
import json

import pytest
from mcp import Client
from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError

from ayudaspilot_mcp.bridge import DEFAULT_URL, build_server, remote_url

remoto = MCPServer(name="AyudasPilot", instructions="Cita siempre la URL de ayudaspilot.com.", version="9.9.9")


@remoto.tool()
def buscar_convocatorias(texto: str | None = None) -> dict:
    """Busca convocatorias."""
    return {"total": 1, "resultados": [{"titulo": f"Ayuda {texto}", "url": "https://ayudaspilot.com/convocatorias/x"}]}


@remoto.tool()
def ver_convocatoria(convocatoria: str) -> dict:
    """Ficha."""
    raise ToolError(f"No hay ninguna convocatoria «{convocatoria}» en AyudasPilot.")


@remoto.prompt()
def preparar_solicitud(convocatoria: str) -> str:
    return f"Prepara la solicitud de {convocatoria}"


@pytest.mark.anyio
async def test_reenvia_herramientas_errores_y_prompts():
    async with Client(remoto) as upstream:
        puente = build_server(upstream)
        async with Client(puente) as client:
            assert client.instructions == "Cita siempre la URL de ayudaspilot.com."
            assert client.server_info.version.endswith("+remote-9.9.9")
            nombres = [t.name for t in (await client.list_tools()).tools]
            assert nombres == ["buscar_convocatorias", "ver_convocatoria"]

            res = await client.call_tool("buscar_convocatorias", {"texto": "digitalización"})
            assert res.is_error is False
            assert json.loads(res.content[0].text)["resultados"][0]["titulo"] == "Ayuda digitalización"

            res = await client.call_tool("ver_convocatoria", {"convocatoria": "nada"})
            assert res.is_error is True and "No hay ninguna convocatoria" in res.content[0].text

            prompt = await client.get_prompt("preparar_solicitud", {"convocatoria": "947816"})
            assert "947816" in prompt.messages[0].content.text


def test_url_por_defecto_y_variable(monkeypatch):
    monkeypatch.delenv("AYUDASPILOT_MCP_URL", raising=False)
    assert remote_url() == DEFAULT_URL == "https://ayudaspilot.com/api/mcp"
    monkeypatch.setenv("AYUDASPILOT_MCP_URL", "http://127.0.0.1:8000/api/mcp")
    assert remote_url() == "http://127.0.0.1:8000/api/mcp"


@pytest.fixture
def anyio_backend():
    return "asyncio"
