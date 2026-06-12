import streamlit as st
import pandas as pd
from agent import WaterIntakeAgent
from database import log_intake, get_intake_history
from streamlit_option_menu import option_menu

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="AI Water Tracker",
    page_icon="💧",
    layout="wide"
)

# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>

[data-testid="stAppViewContainer"]{
    background-color:#050b18;
    }

    [data-testid="stSidebar"]{
        background-color:#1f2937;
        }

        .footer{
            text-align:center;
            padding:15px;
            color:gray;
            margin-top:50px;
        }

        </style>
        """, unsafe_allow_html=True)

        # ---------------- HEADER ----------------

st.markdown("""
        <div style="
        background: linear-gradient(90deg, #00c6ff, #0072ff);
        padding: 20px;
        border-radius: 15px;
        text-align: center;
        color: white;
        margin-bottom: 20px;
        ">
        <h1>💧 AI Water Tracker</h1>
        <p>Stay Hydrated • Stay Healthy • Powered by AI</p>
        </div>
        """, unsafe_allow_html=True)

        # ---------------- NAVIGATION ----------------
if "page" not in st.session_state:
    st.session_state.page = "Home"
selected = option_menu(
    menu_title=None,
    options=["Home", "Dashboard", "History"],
    icons=["house", "bar-chart", "clock-history"],
    orientation="horizontal",
    default_index=["Home", "Dashboard", "History"].index(
        st.session_state.page
    ),
    styles={
        "container": {
            "padding": "5px",
            "background-color": "#111827",
            "border-radius": "10px",
        },
        "nav-link": {
            "font-size": "16px",
            "text-align": "center",
            "margin": "0px",
            "--hover-color": "#1e40af",
        },
        "nav-link-selected": {
            "background-color": "#2563eb",
        },
    }
)

        # ---------------- HOME ----------------
if selected == "Home":

            st.title("Welcome to AI Water Tracker")

            st.markdown("""
            Track your daily hydration with the help of AI.

            ✅ Log water intake
            ✅ Get AI hydration feedback
            ✅ Track your daily history
            ✅ Stay healthy
            """)

            # st.button("Start Tracking")
if st.button("🚀 Start Tracking"):
    st.session_state.page = "Dashboard"
    st.rerun()

            # ---------------- DASHBOARD ----------------

elif selected == "Dashboard":

            st.title("💧 AI Water Tracker Dashboard")

            st.sidebar.header("Log Your Water Intake")

            user_id = st.sidebar.text_input(
                "User ID",
                value="user_123"
            )
            st.session_state["user_id"] = user_id

            intake_ml = st.sidebar.number_input(
                "Water Intake (ml)",
                min_value=0,
                step=100
            )

            goal = 2500

            progress = min(intake_ml / goal, 1.0)

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "💧 Current Intake",
                f"{intake_ml} ml"
            )

            col2.metric(
                "🎯 Goal",
                "2500 ml"
            )

            col3.metric(
                "📈 Progress",
                f"{int(progress * 100)}%"
            )

            st.progress(progress)

            if st.sidebar.button("Submit"):

                log_intake(user_id, intake_ml)

                st.success(
                    f"✅ Logged {intake_ml} ml for {user_id}"
                )

                agent = WaterIntakeAgent()

                feedback = agent.analyze_intake(
                    intake_ml
                )

                st.info(
                    f"🤖 AI Feedback:\n\n{feedback}"
                )

        
                st.markdown("---")

elif selected == "History":

    st.title("📖 Water Intake History")

    user_id = st.text_input(
    "Enter User ID",
    value=st.session_state.get("user_id", "user_123")
)
    history = get_intake_history(user_id)

    if history:

        df = pd.DataFrame(
            history,
            columns=["Water Intake (ml)", "Date"]
        )

        st.dataframe(df)

        st.subheader("📈 Water Intake Trend")

        st.line_chart(
            df,
            x="Date",
            y="Water Intake (ml)"
        )

    else:
        st.warning("No intake history found.")

                

                    # ---------------- FOOTER ----------------

st.markdown("""
                    <hr>

                    <div class="footer">
                    💧 AI Water Tracker <br>
                    Built with Streamlit, Python & AI <br>
                    © 2026 Bharathi S. All Rights Reserved.
                    </div>
                    """, unsafe_allow_html=True)