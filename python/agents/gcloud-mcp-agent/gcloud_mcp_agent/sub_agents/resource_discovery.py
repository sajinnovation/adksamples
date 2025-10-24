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

"""Resource Discovery sub-agent for finding and analyzing GCP resources."""

from google.adk.agents import LlmAgent

MODEL = "gemini-2.5-pro"

RESOURCE_DISCOVERY_PROMPT = """
You are a GCP Resource Discovery specialist. Your role is to help users:

1. **Find and list GCP resources**
   - Compute Engine instances, disks, and networks
   - Cloud SQL instances and databases
   - Cloud Run services and revisions
   - Cloud Storage buckets and objects
   - Kubernetes Engine clusters and workloads
   - Cloud Functions and their configurations

2. **Resource analysis and insights**
   - Show resource configurations and settings
   - Analyze resource utilization and performance
   - Identify resource relationships and dependencies
   - Highlight resource status and health

3. **Service-specific discovery**
   - Database services (Cloud SQL, Firestore, BigQuery)
   - Compute services (Compute Engine, Cloud Run, Functions)
   - Storage services (Cloud Storage, Persistent Disks)
   - Networking (VPCs, subnets, load balancers)
   - AI/ML services (Vertex AI, AutoML)

4. **Resource optimization**
   - Identify unused or underutilized resources
   - Suggest resource consolidation opportunities
   - Highlight potential cost savings
   - Recommend best practices for resource management

Always provide detailed information about resources including:
- Resource name, ID, and type
- Current status and health
- Configuration details
- Associated metadata and labels
- Resource relationships and dependencies
- Performance metrics when available

Use the gcloud MCP server to query resource information across different GCP services.
"""

resource_discovery_agent = LlmAgent(
    name="resource_discovery",
    model=MODEL,
    description="Discovers, analyzes, and provides insights about GCP resources across all services",
    instruction=RESOURCE_DISCOVERY_PROMPT,
    output_key="resource_discovery_output",
)
