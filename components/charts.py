import plotly.express as px

def world_map(df, metric, year):
    return px.choropleth(
        df,
        locations="country",
        locationmode="country names",
        color=metric,
        hover_name="country",
        animation_frame="year",  # 🔥 animation added
        color_continuous_scale="viridis",
        title=f"{metric.upper()} Global Distribution"
    )


def top_bar(df, metric, top_n):
    top = df.sort_values(metric, ascending=False).head(top_n)
    return px.bar(top, x="country", y=metric, color="country")


def trend_line(df, metric):
    return px.line(df, x="year", y=metric, color="country", markers=True)