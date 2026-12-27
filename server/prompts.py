
from fastmcp import FastMCP


def register_prompts(mcp: FastMCP) -> None:
    """Register reusable MCP prompt templates."""

    @mcp.prompt()
    def troubleshoot_aws_issue(
        issue: str,
        environment: str = "Production"
    ) -> str:
        """
        Generate a structured troubleshooting prompt
        for AWS and DevOps infrastructure issues.
        """

        return f"""
You are an experienced AWS and DevOps engineer.

Investigate the following infrastructure issue.

Issue: {issue}

Environment: {environment}

Use the available AWS DevOps knowledge resources
and troubleshooting tools.

Follow this structure:

1. Problem Summary
2. Possible Root Causes
3. Investigation Steps
4. Recommended Solutions
5. Security Considerations
6. Prevention and Monitoring

Important instructions:
- Do not assume unverified infrastructure details.
- Never expose credentials or secrets.
- Recommend safe, least-privilege solutions.
- Clearly identify any assumptions.
- Do not execute infrastructure changes without approval.
"""