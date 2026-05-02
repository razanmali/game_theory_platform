import plotly.express as px


def heatmap(matrix, strategies, title):
    return px.imshow(
        matrix,
        x=strategies,
        y=strategies,
        text_auto=True,
        title=title
    )


def price_chart(df):
    return px.bar(df, x="category", y="price", title="Средние цены")


def scatter(df):
    return px.scatter(df, x="price", y="demand", color="category")