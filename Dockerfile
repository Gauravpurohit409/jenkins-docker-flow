# Curious Layer Workflow Execution Docker Image
FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Install dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    curl \
    jq \
    && rm -rf /var/lib/apt/lists/*

# Copy configuration files first (workflow and MCP servers)
COPY workflow.json /app/workflow.json
COPY mcp_servers.json /app/mcp_servers.json

# Copy execution engine last
COPY execution_engine.py /app/execution_engine.py

# Make execution engine executable
RUN chmod +x /app/execution_engine.py

# Set metadata
LABEL maintainer="curious-layer"
LABEL description="Workflow execution container for Curious Layer"
LABEL version="1.0.0"

# Health check
HEALTHCHECK --interval=30s --timeout=3s --start-period=5s --retries=3 \
    CMD python3 -c "import sys; sys.exit(0)"

# Run the execution engine
CMD ["python3", "/app/execution_engine.py"]
