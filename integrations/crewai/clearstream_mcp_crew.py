"""Drop-in CrewAI multi-agent example connecting all 20 ClearStream Apify Scrapers via clearstream-mcp."""
from __future__ import annotations

import os


def run_competitor_intel_crew(brand_url: str = "https://www.allbirds.com") -> str:
    from crewai import Agent, Crew, Task
    from crewai_tools import MCPServerAdapter
    from mcp import StdioServerParameters

    token = os.environ.get("APIFY_TOKEN")
    if not token:
        raise RuntimeError("Set APIFY_TOKEN (free $5/mo account at https://apify.com/clearstream)")

    server = StdioServerParameters(
        command="npx",
        args=["-y", "clearstream-mcp"],
        env={"APIFY_TOKEN": token},
    )

    with MCPServerAdapter(server) as tools:
        analyst = Agent(
            role="E-Commerce & SEO Competitive Intelligence Analyst",
            goal="Extract competitor pricing, installed apps, active ads, and AI-search GEO readiness.",
            backstory="Specialist in pure-HTTP real-time web extraction using ClearStream MCP tools.",
            tools=tools,
            verbose=True,
        )
        task = Task(
            description=(
                f"Audit {brand_url}: extract best-selling products & tech stack, check AI search crawler "
                "access (/llms.txt + GPTBot/ClaudeBot/PerplexityBot), and summarize the top 3 opportunities."
            ),
            expected_output="Structured markdown competitive intelligence brief with verified metrics.",
            agent=analyst,
        )
        crew = Crew(agents=[analyst], tasks=[task], verbose=True)
        return str(crew.kickoff())


if __name__ == "__main__":
    print(run_competitor_intel_crew())
