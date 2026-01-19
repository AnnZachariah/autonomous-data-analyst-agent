from agent.planner import create_plan
from agent.executor import execute_analysis
from agent.tools import write_report

def run_agent(problem: str):
    print("🧠 Planning...")
    plan = create_plan(problem)
    print(plan)

    print("⚙️ Analyzing...")
    insights = execute_analysis()

    report = f"""
# Autonomous Data Analysis Report

## Problem
{problem}

## Plan
{plan}

{insights}

## Recommendations
- Investigate March operational issues
- Review marketing and conversion funnel
- Check for seasonality or one-off events
"""

    write_report(report)
    print("✅ Report generated.")
