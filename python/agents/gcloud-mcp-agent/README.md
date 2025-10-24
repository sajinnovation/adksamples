# Google Cloud MCP Agent

This agent demonstrates how to integrate with the Google Cloud MCP (Model Context Protocol) server to provide natural language access to Google Cloud Platform resources.

## Overview

The Google Cloud MCP Agent showcases how to:
- Query GCP resources using natural language
- Manage Google Cloud projects and services
- Access billing and monitoring information
- Interact with various GCP APIs through MCP

## Features

- **Project Management**: List and manage GCP projects
- **Resource Discovery**: Find and query various GCP resources
- **Billing Information**: Access billing data and cost analysis
- **Monitoring**: Get insights from Cloud Monitoring and Logging
- **IAM Management**: Query IAM policies and permissions

## Prerequisites

1. **Google Cloud SDK**: Install and authenticate with gcloud CLI
   ```bash
   gcloud auth login
   gcloud auth application-default login
   ```

2. **MCP Server**: Install the gcloud MCP server
   ```bash
   npx @google-cloud/gcloud-mcp init --agent=gemini-cli
   ```

3. **Python Dependencies**: Install the required packages
   ```bash
   pip install -e .
   ```

## Usage

### Basic Usage

```python
from gcloud_mcp_agent.agent import gcloud_agent

# The agent can now interact with GCP resources
response = await gcloud_agent.run("List all my GCP projects")
```

### Example Queries

- "Show me all Cloud SQL instances in my projects"
- "What's my current billing status for this month?"
- "List all Compute Engine instances in us-central1"
- "Show me the IAM policies for project X"
- "Get the logs from Cloud Run service Y"

## Architecture

The agent uses the Google Cloud MCP server to:
1. Parse natural language queries about GCP resources
2. Convert them to appropriate gcloud CLI commands
3. Execute the commands and return structured results
4. Provide context-aware responses about your GCP environment

## Configuration

The agent automatically uses your default gcloud configuration. You can customize the behavior by:

1. Setting specific project IDs
2. Configuring authentication methods
3. Specifying regions and zones
4. Setting up custom resource filters

## Deployment

See the `deployment/` directory for deployment scripts and configurations.

## Examples

### Project Management
```python
# List all projects
await agent.run("Show me all my GCP projects")

# Get project details
await agent.run("Tell me about project my-project-123")
```

### Resource Discovery
```python
# Find Cloud SQL instances
await agent.run("List all Cloud SQL instances")

# Get Compute Engine VMs
await agent.run("Show me all running VMs in us-central1")
```

### Billing and Monitoring
```python
# Check billing
await agent.run("What's my current month's billing?")

# Get monitoring data
await agent.run("Show me the CPU usage for my VMs")
```

## Troubleshooting

1. **Authentication Issues**: Ensure you're logged in with `gcloud auth login`
2. **Permission Errors**: Check that your account has the necessary IAM permissions
3. **MCP Connection**: Verify the MCP server is running with `gemini mcp list`

## Contributing

This is a sample agent for the ADK. For contributions, please follow the repository's contributing guidelines.
