"""
AI Code Evaluator — Streamlit Dashboard

Sends coding problems to LLMs, grades their solutions, and displays
performance analytics across difficulty levels and categories.
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from problems import PROBLEMS
from evaluator import run_evaluation

# ── Page Config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="AI Code Evaluator",
    page_icon="🤖",
    layout="wide",
)


def main():
    st.title("AI Code Evaluator")
    st.markdown(
        "Benchmark LLM coding ability — send problems, execute solutions, grade results."
    )
    st.divider()

    # Sidebar
    with st.sidebar:
        st.header("Configuration")

        api_key = st.text_input(
            "Anthropic API Key",
            type="password",
            help="Required to send problems to Claude. Get yours at console.anthropic.com",
        )

        model = st.selectbox(
            "Model",
            ["claude-sonnet-4-20250514", "claude-haiku-4-5-20251001"],
            format_func=lambda x: "Claude Sonnet 4" if "sonnet" in x else "Claude Haiku 4.5",
        )

        st.divider()

        # Problem selection
        st.subheader("Problems")
        difficulty_filter = st.multiselect(
            "Difficulty",
            ["Easy", "Medium"],
            default=["Easy", "Medium"],
        )
        category_filter = st.multiselect(
            "Category",
            list(set(p["category"] for p in PROBLEMS)),
            default=list(set(p["category"] for p in PROBLEMS)),
        )

        filtered_problems = [
            p for p in PROBLEMS
            if p["difficulty"] in difficulty_filter and p["category"] in category_filter
        ]

        st.caption(f"{len(filtered_problems)} problems selected")

        st.divider()
        st.markdown(
            "**Built by [Mustafaiz Laghari](https://github.com/MustafaizLaghari)**"
        )

    # ── Problem Bank Preview ─────────────────────────────────────────────
    st.header("Problem Bank")

    prob_df = pd.DataFrame([
        {
            "Title": p["title"],
            "Difficulty": p["difficulty"],
            "Category": p["category"],
            "Test Cases": len(p["test_cases"]),
        }
        for p in filtered_problems
    ])

    if not prob_df.empty:
        st.dataframe(prob_df, use_container_width=True, hide_index=True)

    # Problem detail expander
    with st.expander("View Problem Details"):
        for p in filtered_problems:
            st.markdown(f"**{p['title']}** ({p['difficulty']} | {p['category']})")
            st.code(p["prompt"], language="text")
            st.caption(f"Function: `{p['function_name']}` | {len(p['test_cases'])} test cases")
            st.markdown("---")

    st.divider()

    # ── Run Evaluation ───────────────────────────────────────────────────
    st.header("Run Evaluation")

    if not api_key:
        st.info("Enter your Anthropic API key in the sidebar to run evaluations.")
        return

    if not filtered_problems:
        st.warning("No problems match your filters. Adjust in the sidebar.")
        return

    if st.button("Run Evaluation", type="primary"):
        progress_bar = st.progress(0)
        status_text = st.empty()

        def progress_callback(current, total, title):
            progress_bar.progress((current) / total)
            status_text.text(f"Evaluating: {title} ({current + 1}/{total})")

        with st.spinner("Sending problems to Claude..."):
            results = run_evaluation(
                filtered_problems, api_key, model, progress_callback
            )

        progress_bar.progress(1.0)
        status_text.text("Evaluation complete!")

        # Store results in session state
        st.session_state["results"] = results
        st.session_state["model_used"] = model

    # ── Display Results ──────────────────────────────────────────────────
    if "results" not in st.session_state:
        return

    results = st.session_state["results"]
    model_used = st.session_state.get("model_used", "unknown")

    st.divider()
    st.header("Results")

    # ── KPI Cards ────────────────────────────────────────────────────────
    total_problems = len(results)
    perfect_solves = sum(1 for r in results if r.status == "success")
    partial_solves = sum(1 for r in results if r.status == "partial")
    total_tests = sum(r.tests_total for r in results)
    tests_passed = sum(r.tests_passed for r in results)
    avg_latency = sum(r.latency_seconds for r in results) / max(len(results), 1)
    overall_pass_rate = round(tests_passed / max(total_tests, 1) * 100, 1)

    col1, col2, col3, col4, col5 = st.columns(5)
    col1.metric("Overall Pass Rate", f"{overall_pass_rate}%")
    col2.metric("Perfect Solves", f"{perfect_solves}/{total_problems}")
    col3.metric("Tests Passed", f"{tests_passed}/{total_tests}")
    col4.metric("Partial Solves", str(partial_solves))
    col5.metric("Avg Latency", f"{avg_latency:.1f}s")

    st.divider()

    # ── Results Table ────────────────────────────────────────────────────
    results_data = []
    for r in results:
        status_icon = {
            "success": "PASS", "partial": "PARTIAL",
            "failed": "FAIL", "error": "ERROR",
        }.get(r.status, "?")

        results_data.append({
            "Status": status_icon,
            "Problem": r.problem_title,
            "Difficulty": r.difficulty,
            "Category": r.category,
            "Tests Passed": f"{r.tests_passed}/{r.tests_total}",
            "Pass Rate": f"{r.pass_rate}%",
            "Latency": f"{r.latency_seconds}s",
        })

    results_df = pd.DataFrame(results_data)
    st.dataframe(results_df, use_container_width=True, hide_index=True)

    st.divider()

    # ── Charts ───────────────────────────────────────────────────────────
    st.header("Analytics")

    col_c1, col_c2 = st.columns(2)

    with col_c1:
        st.subheader("Pass Rate by Difficulty")
        diff_data = []
        for diff in ["Easy", "Medium"]:
            diff_results = [r for r in results if r.difficulty == diff]
            if diff_results:
                passed = sum(r.tests_passed for r in diff_results)
                total = sum(r.tests_total for r in diff_results)
                diff_data.append({
                    "Difficulty": diff,
                    "Pass Rate": round(passed / max(total, 1) * 100, 1),
                })

        if diff_data:
            fig_diff = px.bar(
                pd.DataFrame(diff_data),
                x="Difficulty", y="Pass Rate",
                color="Difficulty",
                color_discrete_map={"Easy": "#28a745", "Medium": "#ffc107"},
                text="Pass Rate",
            )
            fig_diff.update_layout(
                height=350, margin=dict(t=10, l=10, r=10, b=10),
                yaxis_range=[0, 105], showlegend=False,
            )
            fig_diff.update_traces(texttemplate="%{text}%", textposition="outside")
            st.plotly_chart(fig_diff, use_container_width=True)

    with col_c2:
        st.subheader("Pass Rate by Category")
        cat_data = []
        for cat in set(r.category for r in results):
            cat_results = [r for r in results if r.category == cat]
            passed = sum(r.tests_passed for r in cat_results)
            total = sum(r.tests_total for r in cat_results)
            cat_data.append({
                "Category": cat,
                "Pass Rate": round(passed / max(total, 1) * 100, 1),
            })

        if cat_data:
            cat_df = pd.DataFrame(cat_data).sort_values("Pass Rate", ascending=True)
            fig_cat = px.bar(
                cat_df, x="Pass Rate", y="Category",
                orientation="h", color="Pass Rate",
                color_continuous_scale=["#dc3545", "#ffc107", "#28a745"],
                range_color=[0, 100], text="Pass Rate",
            )
            fig_cat.update_layout(
                height=350, margin=dict(t=10, l=10, r=10, b=10),
                xaxis_range=[0, 105], showlegend=False,
            )
            fig_cat.update_traces(texttemplate="%{text}%", textposition="outside")
            st.plotly_chart(fig_cat, use_container_width=True)

    # Latency chart
    col_c3, col_c4 = st.columns(2)

    with col_c3:
        st.subheader("Response Latency by Problem")
        latency_df = pd.DataFrame([
            {"Problem": r.problem_title, "Latency (s)": r.latency_seconds,
             "Status": r.status}
            for r in results
        ])
        fig_latency = px.bar(
            latency_df, x="Problem", y="Latency (s)",
            color="Status",
            color_discrete_map={
                "success": "#28a745", "partial": "#ffc107",
                "failed": "#dc3545", "error": "#6c757d",
            },
        )
        fig_latency.update_layout(
            height=350, margin=dict(t=10, l=10, r=10, b=10),
            xaxis_tickangle=-45,
        )
        st.plotly_chart(fig_latency, use_container_width=True)

    with col_c4:
        st.subheader("Results Distribution")
        status_counts = {
            "Perfect": perfect_solves,
            "Partial": partial_solves,
            "Failed": sum(1 for r in results if r.status == "failed"),
            "Error": sum(1 for r in results if r.status == "error"),
        }
        status_df = pd.DataFrame([
            {"Status": k, "Count": v}
            for k, v in status_counts.items() if v > 0
        ])
        if not status_df.empty:
            fig_pie = px.pie(
                status_df, values="Count", names="Status",
                color="Status",
                color_discrete_map={
                    "Perfect": "#28a745", "Partial": "#ffc107",
                    "Failed": "#dc3545", "Error": "#6c757d",
                },
            )
            fig_pie.update_layout(height=350, margin=dict(t=10, l=10, r=10, b=10))
            st.plotly_chart(fig_pie, use_container_width=True)

    st.divider()

    # ── Detailed Code Review ─────────────────────────────────────────────
    st.header("Generated Code Review")

    for r in results:
        status_color = {
            "success": "green", "partial": "orange",
            "failed": "red", "error": "gray",
        }.get(r.status, "gray")

        with st.expander(
            f":{status_color}[{r.status.upper()}] {r.problem_title} — "
            f"{r.tests_passed}/{r.tests_total} tests passed"
        ):
            st.code(r.generated_code, language="python")

            if r.compile_error:
                st.error(f"Error: {r.compile_error}")

            st.markdown("**Test Results:**")
            for i, t in enumerate(r.test_results):
                icon = "PASS" if t.passed else "FAIL"
                color = "green" if t.passed else "red"
                st.markdown(f":{color}[{icon}] Test {i+1}: Input `{t.test_input}`")
                if not t.passed:
                    st.markdown(f"&nbsp;&nbsp;&nbsp;&nbsp;Expected: `{t.expected}` | Got: `{t.actual}`")
                    if t.error:
                        st.markdown(f"&nbsp;&nbsp;&nbsp;&nbsp;Error: `{t.error}`")


if __name__ == "__main__":
    main()
