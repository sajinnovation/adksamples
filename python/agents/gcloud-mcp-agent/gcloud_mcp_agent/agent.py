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

"""Google Cloud MCP Agent: Natural language interface to Google Cloud Platform resources."""

from google.adk.agents import LlmAgent
from google.adk.tools.agent_tool import AgentTool

from . import prompt
from .sub_agents.project_manager import project_manager_agent
from .sub_agents.resource_discovery import resource_discovery_agent
from .sub_agents.billing_monitor import billing_monitor_agent
from .sub_agents.security_analyst import security_analyst_agent


MODEL = "gemini-2.5-pro"


gcloud_agent = LlmAgent(
    name="gcloud_agent",
    model=MODEL,
    description=(
        "A comprehensive Google Cloud Platform assistant that helps users "
        "manage, monitor, and analyze their GCP resources through natural "
        "language. Provides insights into projects, billing, security, and "
        "resource utilization across the Google Cloud ecosystem."
    ),
    instruction=prompt.GCLOUD_AGENT_PROMPT,
    output_key="gcloud_agent_output",
    tools=[
        AgentTool(agent=project_manager_agent),
        AgentTool(agent=resource_discovery_agent),
        AgentTool(agent=billing_monitor_agent),
        AgentTool(agent=security_analyst_agent),
    ],
)

root_agent = gcloud_agent
