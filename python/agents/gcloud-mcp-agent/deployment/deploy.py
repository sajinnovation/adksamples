# Copyright 2025 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""Deployment script for the Google Cloud MCP Agent."""

import asyncio
import logging
from pathlib import Path

from google.adk.agents import deploy_agent
from gcloud_mcp_agent import root_agent

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


async def main():
    """Deploy the Google Cloud MCP Agent."""
    logger.info("Starting deployment of Google Cloud MCP Agent...")
    
    try:
        # Deploy the agent
        agent_url = await deploy_agent(
            agent=root_agent,
            agent_name="gcloud-mcp-agent",
            description="Google Cloud Platform assistant with MCP integration",
        )
        
        logger.info(f"Agent deployed successfully at: {agent_url}")
        logger.info("The agent is now ready to handle GCP resource queries!")
        
    except Exception as e:
        logger.error(f"Failed to deploy agent: {e}")
        raise


if __name__ == "__main__":
    asyncio.run(main())
