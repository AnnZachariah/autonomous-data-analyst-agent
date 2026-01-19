from agent.tools import query_sales_db

def execute_analysis():
    df = query_sales_db("SELECT * FROM sales")

    avg = df["revenue"].mean()
    drop = df[df["revenue"] < avg]

    insights = f"""
## Findings
- Average revenue: {avg}

### Revenue below average:
{drop.to_markdown(index=False)}
"""
    return insights
