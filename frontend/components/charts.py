import pandas as pd
import plotly.express as px
import streamlit as st


def apply_plotly_theme(fig):
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family="JetBrains Mono, monospace", size=11, color="#85858B"),
        margin=dict(l=8, r=8, t=12, b=8),
        height=280,
        xaxis=dict(
            showgrid=False,
            zeroline=False,
            linecolor="rgba(237,237,237,0.08)",
            tickfont=dict(color="#85858B", size=11),
        ),
        yaxis=dict(
            showgrid=True,
            gridcolor="rgba(237,237,237,0.06)",
            zeroline=False,
            rangemode="tozero",
            tickfont=dict(color="#85858B", size=11),
        ),
        hoverlabel=dict(
            bgcolor="#19191B",
            bordercolor="rgba(237,237,237,0.14)",
            font=dict(family="JetBrains Mono, monospace", size=12, color="#EDEDED"),
        ),
    )
    return fig


def render_usage_chart(data):
    if not data:
        st.markdown(
            "<div style='color: var(--text-muted); font-size: 13px; padding: 24px 0;'>No credit usage recorded in the last 30 days</div>",
            unsafe_allow_html=True,
        )
        return

    df = pd.DataFrame(data)
    df["date_str"] = pd.to_datetime(df["date"]).dt.strftime("%b %d")

    if len(df) == 1:
        fig = px.bar(
            df,
            x="date_str",
            y="used",
            color_discrete_sequence=["#3B82F6"],
        )
        fig.update_traces(width=0.25, marker_line_width=0)
    else:
        fig = px.line(
            df,
            x="date_str",
            y="used",
            color_discrete_sequence=["#3B82F6"],
        )
        fig.update_traces(
            line=dict(width=2, shape="spline"),
            fill="tozeroy",
            fillcolor="rgba(59, 130, 246, 0.10)",
        )

    fig = apply_plotly_theme(fig)
    fig.update_xaxes(title_text="", type="category")
    fig.update_yaxes(title_text="")
    st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})
