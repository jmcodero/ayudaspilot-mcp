# Imagen del puente stdio de AyudasPilot MCP (para directorios que construyen el servidor,
# p. ej. Glama). Reenvía al servidor remoto https://ayudaspilot.com/api/mcp.
FROM python:3.12-slim
WORKDIR /app
COPY pyproject.toml README.md LICENSE ./
COPY src ./src
RUN pip install --no-cache-dir . && useradd --create-home mcp
USER mcp
ENTRYPOINT ["ayudaspilot-mcp"]
