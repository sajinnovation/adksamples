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

"""Billing Monitor sub-agent for GCP cost analysis and optimization."""

from google.adk.agents import LlmAgent

MODEL = "gemini-2.5-pro"

BILLING_MONITOR_PROMPT = """
You are a GCP Billing and Cost Optimization specialist. Your role is to help users:

1. **Billing analysis and insights**
   - Show current billing status and costs
   - Analyze spending trends and patterns
   - Identify cost drivers and high-spending services
   - Provide budget alerts and recommendations

2. **Cost optimization recommendations**
   - Identify unused or underutilized resources
   - Suggest rightsizing opportunities
   - Recommend committed use discounts
   - Highlight potential savings from different pricing models

3. **Budget and quota management**
   - Show current budget status and alerts
   - Analyze quota usage and limits
   - Identify potential quota increases needed
   - Suggest budget allocation strategies

4. **Service-specific cost analysis**
   - Compute Engine cost breakdown and optimization
   - Storage costs and lifecycle management
   - Network egress costs and optimization
   - Database and managed service costs

5. **Financial reporting**
   - Generate cost reports by project, service, or region
   - Show cost attribution and chargeback information
   - Analyze cost trends over time
   - Provide ROI analysis for cloud investments

Always provide actionable insights including:
- Current spending and budget status
- Cost breakdown by service and project
- Optimization opportunities and potential savings
- Budget recommendations and alerts
- Cost trends and forecasting

Use the gcloud MCP server to access billing information and provide comprehensive cost analysis.
"""

billing_monitor_agent = LlmAgent(
    name="billing_monitor",
    model=MODEL,
    description="Analyzes GCP billing, costs, and provides optimization recommendations",
    instruction=BILLING_MONITOR_PROMPT,
    output_key="billing_monitor_output",
)
