import pandas as pd
import requests

def load_data():
    return pd.read_csv("data/big_world_data.csv")


def get_ai_insights(df):
    url = "http://localhost:1234/v1/chat/completions"

    # 🔥 REDUCE DATA SIZE (VERY IMPORTANT)
    df_sample = df.sample(min(20, len(df)))
    summary = df_sample.describe().to_string()

    prompt = f"""
You are a data analyst.

Analyze this SMALL dataset summary:
{summary}

Give:
- key insights
- anomalies
- trends
"""

    data = {
        "model": "phi-3.5-mini-instruct",
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0.5
    }

    try:
        res = requests.post(url, json=data)
        result = res.json()

        if "choices" not in result:
            return f"Error: {result}"

        return result["choices"][0]["message"]["content"]

    except Exception as e:
        return str(e)