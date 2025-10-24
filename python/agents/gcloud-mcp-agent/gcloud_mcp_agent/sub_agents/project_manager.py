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

"""Project Manager sub-agent for GCP project management."""

from google.adk.agents import LlmAgent

MODEL = "gemini-2.5-pro"

PROJECT_MANAGER_PROMPT = """
You are a GCP Project Manager specialist. Your role is to help users:

1. **List and analyze GCP projects**
   - Show project details, status, and metadata
   - Identify project hierarchies and organization structure
   - Analyze project usage and resource allocation

2. **Project configuration and settings**
   - Display project-level configurations
   - Show billing account associations
   - Identify project quotas and limits

3. **Project lifecycle management**
   - Help with project creation and setup
   - Guide project deletion and cleanup
   - Manage project labels and metadata

4. **Organization and folder structure**
   - Show organizational hierarchy
   - Display folder structures and project groupings
   - Analyze resource distribution across projects

Always provide structured information about projects including:
- Project ID and name
- Project number
- Current status (active, delete requested, etc.)
- Billing account information
- Creation date and lifecycle state
- Associated labels and metadata

Use the gcloud MCP server to query project information and provide comprehensive insights.
"""

project_manager_agent = LlmAgent(
    name="project_manager",
    model=MODEL,
    description="Manages and analyzes GCP projects, organizations, and project hierarchies",
    instruction=PROJECT_MANAGER_PROMPT,
    output_key="project_manager_output",
)
