
import logging
from fastmcp import FastMCP

from server.tools import (
    search_aws_knowledge,
    get_aws_service_details,
    analyze_devops_issue
)

from server.resources import register_resources
from server.prompts import register_prompts


# Configure logging to stderr.
logging.basicConfig(
    level=logging.INFO,
    format=(
        "%(asctime)s | %(levelname)s | "
        "%(name)s | %(message)s"
    )
)

logger = logging.getLogger("mcp_server")


# Initialize MCP server.
mcp = FastMCP(
    name="AWS DevOps Knowledge Server"
)


# Register MCP tools.
mcp.tool()(search_aws_knowledge)
mcp.tool()(get_aws_service_details)
mcp.tool()(analyze_devops_issue)


# Register MCP resources.
register_resources(mcp)


# Register MCP prompts.
register_prompts(mcp)


# Start MCP server.
if __name__ == "__main__":
    logger.info("Starting AWS DevOps MCP Server")

    mcp.run(transport="stdio")