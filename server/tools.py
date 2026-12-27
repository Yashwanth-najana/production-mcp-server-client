
import json
import logging
from pathlib import Path
from typing import Any

logger = logging.getLogger("mcp_server")

DATA_DIR = Path(__file__).resolve().parent / "data"


class KnowledgeBaseError(Exception):
    """Raised when the local knowledge base cannot be accessed."""


def load_dataset(filename: str) -> dict[str, Any]:
    """Load a JSON dataset safely."""

    allowed_files = {
        "aws_services.json",
        "troubleshooting.json"
    }

    if filename not in allowed_files:
        raise KnowledgeBaseError("Requested dataset is unavailable.")

    file_path = DATA_DIR / filename

    try:
        with file_path.open("r", encoding="utf-8") as file:
            return json.load(file)

    except (OSError, json.JSONDecodeError):
        logger.exception("Knowledge base loading failed.")
        raise KnowledgeBaseError(
            "Knowledge base is temporarily unavailable."
        ) from None


def search_aws_knowledge(
    query: str,
    limit: int = 5
) -> dict[str, Any]:
    """
    Search AWS services and DevOps troubleshooting knowledge.
    """

    query = query.strip()

    if not query or len(query) > 200:
        return {
            "success": False,
            "error": "Query must contain 1 to 200 characters."
        }

    if not 1 <= limit <= 10:
        return {
            "success": False,
            "error": "Limit must be between 1 and 10."
        }

    try:
        services_data = load_dataset("aws_services.json")
        issues_data = load_dataset("troubleshooting.json")

        results = []
        search_term = query.casefold()

        for service in services_data["services"]:
            searchable_text = json.dumps(service).casefold()

            if search_term in searchable_text:
                results.append({
                    "type": "aws_service",
                    "id": service["id"],
                    "name": service["name"],
                    "description": service["description"]
                })

        for issue in issues_data["issues"]:
            searchable_text = json.dumps(issue).casefold()

            if search_term in searchable_text:
                results.append({
                    "type": "troubleshooting",
                    "id": issue["id"],
                    "issue": issue["issue"],
                    "category": issue["category"]
                })

        logger.info("Knowledge search completed.")

        return {
            "success": True,
            "query": query,
            "total_results": len(results),
            "results": results[:limit]
        }

    except KnowledgeBaseError:
        return {
            "success": False,
            "error": "Knowledge base is temporarily unavailable."
        }


def get_aws_service_details(
    service_id: str
) -> dict[str, Any]:
    """
    Retrieve detailed information about an AWS service.
    """

    service_id = service_id.strip().upper()

    if not service_id or len(service_id) > 20:
        return {
            "success": False,
            "error": "Provide a valid AWS service ID."
        }

    try:
        data = load_dataset("aws_services.json")

        for service in data["services"]:
            if service["id"].upper() == service_id:
                logger.info("AWS service lookup completed.")

                return {
                    "success": True,
                    "service": service
                }

        return {
            "success": False,
            "error": "AWS service not found."
        }

    except KnowledgeBaseError:
        return {
            "success": False,
            "error": "Knowledge base is temporarily unavailable."
        }


def analyze_devops_issue(
    query: str
) -> dict[str, Any]:
    """
    Find troubleshooting guidance for a DevOps issue.
    """

    query = query.strip()

    if not query or len(query) > 200:
        return {
            "success": False,
            "error": "Issue query must contain 1 to 200 characters."
        }

    try:
        data = load_dataset("troubleshooting.json")
        search_term = query.casefold()

        matches = []

        for issue in data["issues"]:
            searchable_text = json.dumps(issue).casefold()

            if search_term in searchable_text:
                matches.append({
                    "id": issue["id"],
                    "category": issue["category"],
                    "issue": issue["issue"],
                    "possible_causes": issue["possible_causes"],
                    "solutions": issue["solutions"]
                })

        logger.info("DevOps issue analysis completed.")

        return {
            "success": True,
            "query": query,
            "total_matches": len(matches),
            "matches": matches
        }

    except KnowledgeBaseError:
        return {
            "success": False,
            "error": "Knowledge base is temporarily unavailable."
        }