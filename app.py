"""Streamlit MVP health dashboard for screen use, stress, and chronotype."""

# Import necessary libraries
import streamlit as st
import pandas as pd

# --------------------------
# Page configuration & title
# --------------------------
st.set_page_config(page_title="Wellness Dashboard", page_icon="🧘", layout="wide")
st.title("🧘 Wellness Dashboard")
st.write(
    "A simple snapshot of how your chronotype and screen habits might influence daily stress."
)

# --------------------------
# Sidebar: user inputs
# --------------------------
st.sidebar.header("Today's Check-in")
chronotype = st.sidebar.radio(
    "Select your chronotype",
    options=["Morning type", "Intermediate type", "Evening type"],
)

screen_hours = st.sidebar.slider(
    "How many hours of screen use today?",
    min_value=0,
    max_value=16,
    value=4,
    step=1,
)

screen_before_bed = st.sidebar.checkbox("Used screens within 1 hour before bed", value=False)

# --------------------------
# Predicted stress model (rule-based)
# --------------------------
BASELINE_STRESS = 5.0
stress_score = BASELINE_STRESS

# Chronotype adjustment
if chronotype == "Evening type":
    stress_score += 2

# Bedtime screen use adjustment
if screen_before_bed:
    stress_score += 1

# Daily screen hours adjustment (0.5 per hour above 2)
if screen_hours > 2:
    stress_score += 0.5 * (screen_hours - 2)

# Cap at maximum of 10 and round to one decimal place
stress_score = min(stress_score, 10)
stress_score = round(stress_score, 1)

# Stress category and color coding
if stress_score < 4:
    stress_category = "Low"
    stress_color = "#2ecc71"  # green
elif stress_score < 7:
    stress_category = "Moderate"
    stress_color = "#f1c40f"  # yellow
else:
    stress_category = "High"
    stress_color = "#e74c3c"  # red

# --------------------------
# Dashboard metrics
# --------------------------
col1, col2, col3 = st.columns(3)

with col1:
    st.subheader("Chronotype")
    st.write(f"**{chronotype}**")

with col2:
    st.subheader("Screen Time Today")
    st.metric(label="Hours", value=f"{screen_hours}h")

with col3:
    st.subheader("Predicted Stress")
    stress_html = f"""
    <div style='padding: 0.5rem 1rem; border-radius: 0.5rem; background-color: {stress_color}; color: white;'>
        <span style='font-size: 2rem; font-weight: bold;'>{stress_score}/10</span><br/>
        <span style='font-size: 1rem;'>{stress_category} stress</span>
    </div>
    """
    st.markdown(stress_html, unsafe_allow_html=True)

# --------------------------
# Hypothetical weekly trends (dummy data)
# --------------------------
# Create a week-long dataframe showing higher stress on high screen days
weekly_data = pd.DataFrame(
    {
        "Day": ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"],
        "Screen Hours": [3, 5, 4, 6, 8, 7, 2],
    }
)
weekly_data["Stress Level"] = (
    BASELINE_STRESS
    + 0.5 * weekly_data["Screen Hours"].clip(lower=2)  # increase stress with screen hours
)
weekly_data["Stress Level"] = weekly_data["Stress Level"].clip(upper=10)
weekly_data = weekly_data.set_index("Day")

st.subheader("📈 Weekly Screen & Stress Trends (illustrative)")
st.line_chart(weekly_data)

# --------------------------
# Insights & tips
# --------------------------
insight_text = ""

if stress_category == "High":
    insight_text += (
        "Your stress level is high. Consider reducing screen time, especially at night, "
        "to improve sleep and stress. "
    )
elif stress_category == "Moderate":
    insight_text += (
        "Your stress level is moderate. Small changes such as shorter evening screen sessions "
        "could help bring it down. "
    )
else:
    insight_text += "Your stress level is low. Good job balancing screen time and rest! "

if chronotype == "Evening type":
    insight_text += (
        "As an evening type, aim for a consistent sleep schedule to keep your rhythm aligned."
    )
elif chronotype == "Morning type":
    insight_text += (
        "Morning types benefit from winding down early—keep evenings calm to maintain energy."
    )
else:
    insight_text += (
        "Intermediate types thrive on balance—keep monitoring habits that boost your well-being."
    )

with st.expander("See personalized insights"):
    st.write(insight_text)

st.caption("This MVP uses a simple rule-based model for demonstration purposes.")
