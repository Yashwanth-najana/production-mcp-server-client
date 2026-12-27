cat > README.md <<'EOF'
# Production MCP Server & Client - AWS DevOps Knowledge Assistant

## Project Overview

This project implements a local Model Context Protocol (MCP) server and client using Python and FastMCP.

The server provides AWS service knowledge and DevOps troubleshooting guidance through MCP tools, resources, and prompts.

The client connects to the server using STDIO transport, discovers available capabilities, invokes tools, reads resources, and retrieves reusable prompts.

## Architecture

See [Architecture Diagram](docs/architecture.mmd).

## Technology Stack

- Python 3
- FastMCP
- Model Context Protocol (MCP)
- JSON
- STDIO Transport
- Git and GitHub

## Project Structure

```text
production-mcp-server-client/
├── server/
│   ├── __init__.py
│   ├── main.py
│   ├── tools.py
│   ├── resources.py
│   ├── prompts.py
│   └── data/
│       ├── aws_services.json
│       └── troubleshooting.json
├── client/
│   ├── __init__.py
│   └── main.py
├── docs/
│   ├── architecture.mmd
│   ├── SECURITY.md
│   └── DEMO.md
├── logs/
├── requirements.txt
├── .gitignore
└── README.md