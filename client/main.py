
import asyncio
import logging
import sys
from pathlib import Path

from fastmcp import Client
from fastmcp.client.transports import StdioTransport


# Configure client logging.
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

logger = logging.getLogger("mcp_client")


# Project paths.
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Configure STDIO transport.
transport = StdioTransport(
    command=sys.executable,
    args=["-m", "server.main"],
    cwd=str(PROJECT_ROOT),
    keep_alive=False
)

# Configure MCP Roots.
PROJECT_ROOT_URI = PROJECT_ROOT.as_uri()


async def main():
    """Connect to MCP server and demonstrate its capabilities."""

    logger.info("Connecting to AWS DevOps MCP Server...")

    try:
        async with Client(
            transport,
            roots=[PROJECT_ROOT_URI]
        ) as client:

            print("\n===================================")
            print("       AWS DEVOPS MCP CLIENT")
            print("===================================")

            # 1. Display configured Roots.
            print("\n--- CLIENT ROOTS ---")
            print(f"Root: {PROJECT_ROOT_URI}")

            # 2. Discover tools.
            print("\n--- DISCOVERING TOOLS ---")

            tools = await client.list_tools()

            for tool in tools:
                print(f"Tool: {tool.name}")

            print(f"Total tools discovered: {len(tools)}")

            # 3. Discover resources.
            print("\n--- DISCOVERING RESOURCES ---")

            resources = await client.list_resources()

            for resource in resources:
                print(f"Resource: {resource.uri}")

            print(f"Total resources discovered: {len(resources)}")

            # 4. Discover prompts.
            print("\n--- DISCOVERING PROMPTS ---")

            prompts = await client.list_prompts()

            for prompt in prompts:
                print(f"Prompt: {prompt.name}")

            print(f"Total prompts discovered: {len(prompts)}")

            # 5. Tool 1: AWS service details.
            print("\n--- TOOL 1: AWS SERVICE DETAILS ---")

            ec2_result = await client.call_tool(
                "get_aws_service_details",
                {"service_id": "EC2"}
            )

            print("EC2 Details:")
            print(ec2_result.data)

            # 6. Tool 2: Search AWS knowledge.
            print("\n--- TOOL 2: SEARCH AWS KNOWLEDGE ---")

            search_result = await client.call_tool(
                "search_aws_knowledge",
                {
                    "query": "Amazon S3",
                    "limit": 5
                }
            )

            print("Search Results:")
            print(search_result.data)

            # 7. Tool 3: Analyze DevOps issue.
            print("\n--- TOOL 3: ANALYZE DEVOPS ISSUE ---")

            issue_result = await client.call_tool(
                "analyze_devops_issue",
                {
                    "query": "CrashLoopBackOff"
                }
            )

            print("Troubleshooting Results:")
            print(issue_result.data)

            # 8. Error-handling tests.
            print("\n--- ERROR HANDLING TESTS ---")

            # Test 1: Invalid AWS service ID.
            print("\nTest 1: Invalid AWS service ID")

            invalid_service = await client.call_tool(
                "get_aws_service_details",
                {"service_id": "UNKNOWN"}
            )

            print("Result:", invalid_service.data)

            # Test 2: Empty search query.
            print("\nTest 2: Empty search query")

            empty_search = await client.call_tool(
                "search_aws_knowledge",
                {
                    "query": "",
                    "limit": 5
                }
            )

            print("Result:", empty_search.data)

            # Test 3: Empty troubleshooting query.
            print("\nTest 3: Empty troubleshooting query")

            empty_issue = await client.call_tool(
                "analyze_devops_issue",
                {"query": ""}
            )

            print("Result:", empty_issue.data)

            # 9. Read AWS services resource.
            print("\n--- READING AWS SERVICES RESOURCE ---")

            services_resource = await client.read_resource(
                "aws://knowledge/services"
            )

            print("AWS Services Resource:")
            print(services_resource)

            # 10. Read troubleshooting resource.
            print("\n--- READING TROUBLESHOOTING RESOURCE ---")

            troubleshooting_resource = await client.read_resource(
                "aws://knowledge/troubleshooting"
            )

            print("Troubleshooting Resource:")
            print(troubleshooting_resource)

            # 11. Retrieve reusable prompt.
            print("\n--- RETRIEVING MCP PROMPT ---")

            prompt_result = await client.get_prompt(
                "troubleshoot_aws_issue",
                {
                    "issue": "Kubernetes pod CrashLoopBackOff",
                    "environment": "Production"
                }
            )

            print("Troubleshooting Prompt:")
            print(prompt_result)

            # Demonstration completed.
            print("\n===================================")
            print("  MCP CLIENT DEMONSTRATION COMPLETE")
            print("===================================")

    except Exception:
        logger.exception("MCP client operation failed.")
        raise


if __name__ == "__main__":
    asyncio.run(main())