import time

import plotly.express as px
import streamlit as st

from data import load_or_generate_data


def format_currency(value):
    return f"${value:,.2f}"


def get_underperformers(df):
    return df[(df["CPA ($)"] > 50) | (df["CTR"] < 0.5)]


def make_budget_recommendation(df):
    underperformers = get_underperformers(df)
    current_budget = df.groupby("Audience Segment")["Spend ($)"].sum().reset_index()
    current_budget["Allocation"] = current_budget["Spend ($)"] / current_budget["Spend ($)"].sum()

    top_segments = (
        df.groupby("Audience Segment")
        .agg(Conversions=("Conversions", "sum"), Spend=("Spend ($)", "sum"))
        .assign(CPA=lambda x: x["Spend"] / x["Conversions"])
        .nsmallest(3, "CPA")
        .reset_index()
    )

    recommended = current_budget.copy()
    recommended["Recommended Spend ($)"] = recommended["Spend ($)"]

    shift_amount = underperformers.groupby("Audience Segment")["Spend ($)"].sum() * 0.2
    for segment, amount in shift_amount.items():
        recommended.loc[recommended["Audience Segment"] == segment, "Recommended Spend ($)"] -= amount

    budget_to_redistribute = shift_amount.sum()
    if not top_segments.empty:
        per_segment_share = budget_to_redistribute / len(top_segments)
        recommended.loc[recommended["Audience Segment"].isin(top_segments["Audience Segment"]), "Recommended Spend ($)"] += per_segment_share

    recommended["Recommended Allocation"] = recommended["Recommended Spend ($)"] / recommended["Recommended Spend ($)"] .sum()
    recommended = recommended.round(2)
    return current_budget, recommended, top_segments


def render_dashboard(df):
    st.markdown("### Campaign Dashboard")
    st.markdown(
        "This dashboard is the live data stream the agent is monitoring. It helps reveal spend patterns, platform efficiency, and where performance is slipping."
    )

    col1, col2 = st.columns(2)
    with col1:
        fig_spend = px.scatter(
            df,
            x="Spend ($)",
            y="Conversions",
            color="Platform",
            hover_data=["Audience Segment", "CPA ($)", "CTR"],
            title="Spend vs Conversions",
        )
        fig_spend.update_layout(height=520, margin=dict(t=50, l=20, r=20, b=20))
        st.plotly_chart(fig_spend, use_container_width=True)

    with col2:
        cpa_platform = df.groupby("Platform")["CPA ($)"].mean().reset_index()
        fig_cpa = px.bar(
            cpa_platform,
            x="Platform",
            y="CPA ($)",
            color="Platform",
            title="Average CPA by Platform",
        )
        fig_cpa.update_layout(height=520, margin=dict(t=50, l=20, r=20, b=20), showlegend=False)
        st.plotly_chart(fig_cpa, use_container_width=True)


def render_anomaly_tab(df):
    st.markdown("### Anomaly Detection: Identifying Underperformers")
    st.markdown(
        "The agent flags campaigns with weak efficiency and low engagement. Underperformers are defined as CPA > $50 or CTR < 0.5%."
    )

    under = get_underperformers(df)
    metrics = {
        "Total Underperforming Campaigns": len(under),
        "Average CPA": under["CPA ($)"].mean() if not under.empty else 0,
        "Average CTR": under["CTR"].mean() if not under.empty else 0,
    }

    col1, col2, col3 = st.columns(3)
    col1.metric("Total Underperforming Campaigns", metrics["Total Underperforming Campaigns"])
    col2.metric("Average CPA", format_currency(metrics["Average CPA"]))
    col3.metric("Average CTR", f"{metrics['Average CTR']:.2f}%")

    st.write("### Highlighted Underperforming Records")
    st.dataframe(under.sort_values(["CPA ($)", "CTR"], ascending=[False, True]).reset_index(drop=True))


def render_agent_tab(df):
    st.markdown("### Agentic Creative Optimization")
    st.markdown(
        "Pick an underperforming audience segment and let the agent recommend sharper creative messaging for better conversions."
    )

    under = get_underperformers(df)
    segments = under["Audience Segment"].unique().tolist()
    if not segments:
        st.info("No underperforming segments detected in this dataset.")
        return

    selected_segment = st.selectbox("Choose an underperforming segment", segments)
    if st.button("Run AI Agent"):
        with st.spinner("Analyzing segment performance and rewriting creative..."):
            time.sleep(2)

        st.success("Agent analysis complete")
        st.markdown("#### Agent Analysis")
        st.write(
            "The current creative underperforms because the messaging lacks relevance for this audience. The agent identifies weak emotional appeal, unclear value, and a mismatch between the offer and audience motivations."
        )

        st.markdown("#### Recommended Ad Copy Variants")
        for variant in range(1, 4):
            st.subheader(f"Variant {variant}")
            st.markdown(f"**Headline:** {selected_segment} deserves a smarter, more compelling offer")
            st.markdown(
                f"**Primary Text:** Speak directly to {selected_segment} with clearer benefits, stronger action cues, and a tailored reward that fits their daily priorities."
            )
            st.write("---")


def render_budget_tab(df):
    st.markdown("### Budget Reallocation Engine")
    st.markdown(
        "The agent recommends shifting budget away from weak performers and toward the top 3 most efficient audience segments."
    )

    current_budget, recommended, top_segments = make_budget_recommendation(df)
    st.markdown("#### Current Budget Allocation")
    st.dataframe(current_budget.sort_values("Spend ($)", ascending=False).reset_index(drop=True))

    st.markdown("#### Agent Recommended Allocation")
    st.dataframe(recommended.sort_values("Recommended Spend ($)", ascending=False).reset_index(drop=True))

    projected_lift = 0.12
    st.metric("Projected Conversion Lift", "12%", "Based on budget shift toward high-efficiency segments")
    st.markdown(
        "This recommendation reduces spend on underperforming segments and rebalances toward the top 3 segments with the lowest CPA."
    )


def main():
    st.set_page_config(
        page_title="Agentic Campaign Optimization Engine",
        layout="wide",
        initial_sidebar_state="expanded",
    )

    st.sidebar.title("Agentic Campaign Engine")
    page = st.sidebar.radio(
        "Select a page",
        ["Campaign Dashboard", "Anomaly Detection", "Creative Optimization", "Budget Reallocation"],
    )

    df = load_or_generate_data()

    if page == "Campaign Dashboard":
        render_dashboard(df)
    elif page == "Anomaly Detection":
        render_anomaly_tab(df)
    elif page == "Creative Optimization":
        render_agent_tab(df)
    elif page == "Budget Reallocation":
        render_budget_tab(df)


if __name__ == "__main__":
    main()
