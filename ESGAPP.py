import streamlit as st
import pandas as pd
import plotly.graph_objects as go

# --- PAGE SETUP ---
st.set_page_config(page_title="ESG Investor DNA", page_icon="📈")

# --- DATA: Profile Definitions ---
PROFILES = {
    "The ESG Champion": {
        "color": "#2E7D32", 
        "ret": 9, "imp": 9,
        "traits": [
            "Believes sustainability is a key driver of long-term financial success.",
            "Integrates ESG factors into the core of their investment analysis.",
            "Willing to hold positions through volatility to achieve systemic change."
        ]
    },
    "The Performance Pro": {
        "color": "#1565C0", 
        "ret": 9, "imp": 1,
        "traits": [
            "Prioritizes market-leading returns and capital growth above all else.",
            "Uses ESG data primarily as a filter to avoid high-risk 'red flag' companies.",
            "Will quickly rotate capital out of 'green' funds if they lag behind benchmarks."
        ]
    },
    "The Impact Purist": {
        "color": "#EF6C00", 
        "ret": 1, "imp": 9,
        "traits": [
            "Prioritizes measurable social and environmental outcomes over high yields.",
            "Willingly accepts lower returns to ensure their capital does no harm.",
            "Focuses heavily on excluding harmful industries (Tobacco, Weapons, etc.)."
        ]
    },
    "The Cautious Observer": {
        "color": "#546E7A", 
        "ret": 1, "imp": 1,
        "traits": [
            "Relies on traditional financial metrics like P/E ratios and cash flow.",
            "Remains skeptical of the current quality and consistency of ESG reporting.",
            "Prefers broad market indices over specialized or thematic sustainability funds."
        ]
    }
}

# --- UI ---
st.title("🎯 Investor DNA: The ESG Quadrant")
st.write("Determine your style based on **Financial Growth** vs. **Social Values**.")

with st.form("esg_quiz"):
    # Group A: Financial Return Score
    st.subheader("Financial Return Focus")
    q1 = st.select_slider(
        "1. How important is it that your portfolio outperforms the S&P 500?",
        options=list(range(11)), value=5,
        help="0 = Not Important, 10 = Essential for my strategy."
    )
    
    q2 = st.select_slider(
        "2. Would you move your money if a 'Green' fund underperformed for two years?",
        options=list(range(11)), value=5,
        help="0 = No (Stay for the impact), 10 = Yes (Financial profit comes first)."
    )

    st.divider()
    
    # Group B: Impact Focus
    st.subheader("Impact Focus")
    q3 = st.select_slider(
        "3. How important is it that your investments actively reduce carbon emissions?",
        options=list(range(11)), value=5,
        help="0 = Not Important, 10 = Very Important."
    )
    
    q4 = st.select_slider(
        "4. Do you want to avoid 'Sin Stocks' (Tobacco, Weapons) even if they are profitable?",
        options=list(range(11)), value=5,
        help="0 = Not Important, 10 = Very Important."
    )
    
    q5 = st.select_slider(
        "5. Do you believe investors have a responsibility to solve social inequality?",
        options=list(range(11)), value=5,
        help="0 = Not Important, 10 = Very Important."
    )

    submitted = st.form_submit_button("Analyze My Profile")

if submitted:
    # 1. Calculate Scores (rounded to 1 decimal place)
    return_score = round((q1 + q2) / 2, 1)
    impact_score = round((q3 + q4 + q5) / 3, 1)
    
    # 2. Logic to determine quadrant
    if return_score >= 5 and impact_score >= 5:
        result_key = "The ESG Champion"
    elif return_score >= 5 and impact_score < 5:
        result_key = "The Performance Pro"
    elif return_score < 5 and impact_score >= 5:
        result_key = "The Impact Purist"
    else:
        result_key = "The Cautious Observer"
        
    data = PROFILES[result_key]

    # 3. Result Header
    st.markdown(f"""
        <div style="background-color:{data['color']}; padding:20px; border-radius:10px; text-align:center;">
            <h1 style="color:white; margin:0;">{result_key}</h1>
        </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.subheader("Your Characteristics")
        for trait in data['traits']:
            st.markdown(f"• {trait}")
        
        st.write(f"**Return Focus Score:** `{return_score}/10`")
        st.write(f"**Impact Focus Score:** `{impact_score}/10`")

    with col2:
        # Scatter Plot
        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=[return_score], y=[impact_score],
            mode='markers+text',
            text=['YOU'], textposition="top center",
            marker=dict(size=20, color=data['color'], line=dict(width=2, color='Black'))
        ))
        fig.update_layout(
            xaxis=dict(title="Financial Growth Focus", range=[0, 10]),
            yaxis=dict(title="Impact Focus", range=[0, 10]),
            shapes=[
                dict(type="line", x0=5, x1=5, y0=0, y1=10, line=dict(color="Gray", dash="dash")),
                dict(type="line", x0=0, x1=10, y0=5, y1=5, line=dict(color="Gray", dash="dash"))
            ],
            height=300, margin=dict(l=20, r=20, t=20, b=20)
        )
        st.plotly_chart(fig, use_container_width=True)

    # 4. Comparison Table
    st.divider()
    st.subheader("Comparison with Other Profiles")
    
    comp_list = []
    for name, p_data in PROFILES.items():
        # Distance calculation for match percentage
        dist = ((return_score - p_data['ret'])**2 + (impact_score - p_data['imp'])**2)**0.5
        similarity = max(0, 100 - (dist * 8))
        
        comp_list.append({
            "Profile Type": name,
            "Primary Orientation": "Growth & Values" if "Champion" in name else ("Profit Driven" if "Pro" in name else ("Values Driven" if "Purist" in name else "Market Traditional")),
            "Match Percentage": f"{int(similarity)}%"
        })
    
    st.table(pd.DataFrame(comp_list))