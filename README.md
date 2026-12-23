# AyudasPilot MCP

<!-- mcp-name: com.ayudaspilot/subvenciones -->

[![PyPI](https://img.shields.io/pypi/v/ayudaspilot-mcp)](https://pypi.org/project/ayudaspilot-mcp/) [![AyudasPilot MCP en Glama](https://glama.ai/mcp/servers/jmcodero/ayudaspilot-mcp/badges/score.svg)](https://glama.ai/mcp/servers/jmcodero/ayudaspilot-mcp)

Servidor [MCP](https://modelcontextprotocol.io) oficial de **[AyudasPilot](https://ayudaspilot.com)**: conecta Claude, ChatGPT, Cursor o cualquier asistente compatible con MCP a las **subvenciones y ayudas públicas de España**. Incluye todas las convocatorias registradas en la Base de Datos Nacional de Subvenciones (BDNS): Estado, las 17 comunidades autónomas y las entidades locales, actualizadas cada 6 horas, más el histórico de concesiones y los organismos que las conceden.

Pregúntale a tu asistente cosas como:

- *«¿Qué ayudas a la digitalización para pymes hay abiertas en Andalucía?»*
- *«Tengo una bodega en La Rioja y quiero exportar y renovar maquinaria: ¿qué subvenciones me encajan?»*
- *«¿Qué convocatorias para empresas de hostelería cierran en los próximos 15 días en la Comunitat Valenciana?»*
- *«Prepárame la solicitud de la convocatoria BDNS 947816: requisitos, documentación y criterios.»*
- *«¿Qué subvenciones ha recibido la empresa con CIF B12345678 y de qué organismos?»*
- *«¿Cuántas ayudas hay abiertas ahora en Galicia y cuánto dinero suman?»*

Cada respuesta incluye el enlace a la ficha en ayudaspilot.com y, cuando existe, a la fuente oficial de la BDNS, para que el asistente cite la fuente.

## Herramientas

| Herramienta | Qué hace |
|---|---|
| `buscar_convocatorias` | Busca por texto, comunidad o provincia, sector CNAE, tipo de beneficiario, dotación y plazo. Solo abiertas por defecto. |
| `ver_convocatoria` | Ficha completa: requisitos, criterios, documentación, cuantía, plazo, bases reguladoras, probabilidad e importe estimados, enlace BDNS. |
| `convocatorias_que_cierran_pronto` | Las que cierran en los próximos N días, de la más urgente a la menos. |
| `recomendar_convocatorias` | Ordena las convocatorias abiertas por encaje con la descripción de una empresa o proyecto. |
| `panorama_ayudas` | Cifras de las ayudas abiertas en España o en una comunidad: número, dotación, ámbitos, cierres próximos. |
| `buscar_beneficiario` | Empresas y entidades (con CIF) que han recibido subvenciones, por nombre o CIF. |
| `ver_beneficiario` | Ayudas recibidas por una empresa o entidad: totales por año y últimas concesiones. |
| `ranking_organismos` | Organismos que más importe en subvenciones han concedido. |
| `ver_organismo` | Perfil de un organismo concedente y sus mayores beneficiarios. |

Incluye también tres *prompts* listos: `ayudas_para_mi_empresa`, `preparar_solicitud` y `radiografia_beneficiario`.

Todas las herramientas son de solo lectura y no necesitan cuenta ni clave.

## Instalación

### Opción 1: servidor remoto (recomendada, sin instalar nada)

URL del servidor: `https://ayudaspilot.com/api/mcp` (Streamable HTTP, sin autenticación)

- **Claude (web y escritorio):** Personalizar → Conectores → Añadir → *Add custom connector* → pega la URL.
- **ChatGPT:** chatgpt.com/plugins → **+** → *Add custom MCP server* → pega la URL y elige *No authentication*.
- **Claude Code:** `claude mcp add --transport http ayudaspilot https://ayudaspilot.com/api/mcp`
- **Cursor** (`.cursor/mcp.json`) y otros clientes con soporte HTTP:

```json
{
  "mcpServers": {
    "ayudaspilot": {
      "url": "https://ayudaspilot.com/api/mcp"
    }
  }
}
```

- **VS Code:** `code --add-mcp '{"name":"ayudaspilot","type":"http","url":"https://ayudaspilot.com/api/mcp"}'`
- **Gemini CLI:** `gemini mcp add --transport http ayudaspilot https://ayudaspilot.com/api/mcp`

### Opción 2: local con `uvx` (stdio)

Para clientes que solo lanzan servidores locales, como la configuración clásica de Claude Desktop. Requiere [uv](https://docs.astral.sh/uv/):

```json
{
  "mcpServers": {
    "ayudaspilot": {
      "command": "uvx",
      "args": ["ayudaspilot-mcp"]
    }
  }
}
```

En Claude Code: `claude mcp add ayudaspilot -- uvx ayudaspilot-mcp`

El paquete es un puente ligero: expone por stdio las mismas herramientas y reenvía cada petición al servidor remoto, así que siempre tienes la versión al día. Necesita conexión a internet.

## Pruébalo antes de instalarlo

El servidor está en el registro oficial de MCP (`com.ayudaspilot/subvenciones`) y en [Glama](https://glama.ai/mcp/servers/jmcodero/ayudaspilot-mcp), donde puedes ver sus herramientas y su nota de calidad, y probarlo en línea con el [MCP Inspector](https://glama.ai/mcp/inspector) sin instalar nada.

## Ejecutarlo tú mismo

```bash
pip install ayudaspilot-mcp
ayudaspilot-mcp            # stdio, contra https://ayudaspilot.com/api/mcp
```

Variable de entorno: `AYUDASPILOT_MCP_URL` (o `--url`) para apuntar a otro servidor.

## Datos, privacidad y límites

- **Fuentes:** BDNS (Sistema Nacional de Publicidad de Subvenciones y Ayudas Públicas): convocatorias y concesiones. Cada convocatoria enlaza a sus bases o a su extracto en el boletín oficial. Más detalle en [ayudaspilot.com/fuentes](https://ayudaspilot.com/fuentes) y [metodología](https://ayudaspilot.com/metodologia).
- **Plazos:** el estado y los días restantes se calculan con el plazo publicado a fecha de la consulta. Confirma siempre plazos y requisitos en las bases oficiales.
- **Estimaciones:** la probabilidad de concesión y el importe estimado son orientativos, no datos oficiales.
- **Privacidad:** solo se consultan beneficiarios que son personas jurídicas (con CIF). Las personas físicas no se buscan ni se devuelven.
- **De minimis:** las concesiones no indican qué ayudas son de minimis. Para tu límite, consulta el certificado oficial de la BDNS.
- **Uso razonable:** hay un límite de peticiones por conexión para proteger el servicio.

## Desarrollo

```bash
uv venv && uv pip install -e ".[dev]"
pytest -q && ruff check src tests
```

## Licencia

Código bajo licencia MIT. Los datos de origen son información pública de la BDNS; las cifras elaboradas por AyudasPilot se publican bajo CC BY 4.0 («Fuente: AyudasPilot, a partir de la BDNS», con enlace).
