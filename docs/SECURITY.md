

\# Security Documentation



\## 1. Overview



The AWS DevOps MCP Server provides read-only access to a local AWS and DevOps knowledge base through the Model Context Protocol (MCP).



Security is considered across the client, transport, server, and knowledge base.



\## 2. Transport Security



\- Uses STDIO transport for local client-server communication.

\- Does not expose a network listener or public endpoint.

\- Server runs as a local subprocess.

\- Access is subject to the operating system user and process permissions.



STDIO is appropriate for this local development environment.



For remote production deployment, Streamable HTTP should be configured with appropriate authentication and authorization.



\## 3. Input Validation



All tools validate user input.



\- Search queries must contain 1 to 200 characters.

\- Search result limits must be between 1 and 10.

\- AWS service IDs must contain valid input.

\- Empty troubleshooting queries are rejected.

\- Dataset filenames are restricted using an allowlist.



\## 4. Least Privilege



\- Knowledge base tools provide read-only operations.

\- No infrastructure modification commands are exposed.

\- No arbitrary filesystem paths are accepted.

\- Only approved JSON datasets can be loaded.

\- MCP Roots advertise the project directory to the server.



Note: MCP Roots communicate filesystem boundaries but do not independently enforce operating system access restrictions.



\## 5. Credential Protection



\- No AWS access keys or passwords are stored in source code.

\- No credentials are required for the local knowledge base.

\- AWS IAM roles are recommended when integrating with AWS services.

\- Secrets must not be printed in logs or returned in tool responses.



\## 6. Error Handling



\- Invalid inputs return structured error responses.

\- Missing or invalid JSON datasets are handled safely.

\- Internal exceptions are logged on the server side.

\- Detailed internal filesystem errors are not exposed to clients.



\## 7. Logging and Monitoring



\- Python logging is used for server and client events.

\- Logs are written to stderr to avoid interfering with STDIO protocol messages.

\- Sensitive information must not be included in log messages.



\## 8. Production Security Recommendations



For a production deployment:



1\. Implement authentication and authorization for remote clients.

2\. Use TLS for remote transport.

3\. Apply least-privilege IAM policies.

4\. Store secrets in AWS Secrets Manager or an equivalent secret manager.

5\. Enable audit logging and monitoring.

6\. Validate all external input.

7\. Regularly update dependencies.

8\. Perform security testing before deployment.



\## 9. Security Summary



The current implementation uses local STDIO communication, read-only tools, dataset allowlisting, input validation, and sanitized error responses.



It is designed as a secure local development prototype, not a fully authenticated multi-user production service.

