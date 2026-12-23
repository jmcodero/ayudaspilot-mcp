"""Punto de entrada: `ayudaspilot-mcp` sirve por stdio el servidor remoto de AyudasPilot."""
from __future__ import annotations

import argparse
import logging

import anyio

from . import __version__
from .bridge import DEFAULT_URL, remote_url, serve_stdio


def main() -> None:
    parser = argparse.ArgumentParser(
        prog="ayudaspilot-mcp",
        description="Servidor MCP de AyudasPilot (stdio). Reenvía al servidor remoto " + DEFAULT_URL,
    )
    parser.add_argument("--url", default=None, help=f"URL del servidor remoto (por defecto {remote_url()})")
    parser.add_argument("--version", action="version", version=f"ayudaspilot-mcp {__version__}")
    args = parser.parse_args()
    # httpx registra cada petición en INFO; en stdio solo ensucia los logs del cliente.
    for name in ("httpx", "httpx2", "mcp"):
        logging.getLogger(name).setLevel(logging.WARNING)
    anyio.run(serve_stdio, args.url)


if __name__ == "__main__":
    main()
