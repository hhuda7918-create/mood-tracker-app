import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime

# ====== PAGE SETTINGS ======
st.set_page_config(
    page_title="MindGuard AI",
    page_icon="🧠",
    layout="centered"
)

# ====== CUSTOM UI ======
st.markdown("""
<style>

.stApp {
    background: linear-gradient(to bottom, #0f172a, #1e293b);
    color: white;
}

h1 {
    color: #38bdf8;
    text-align: center;
    font-size: 50px;
}

h2, h3 {
    color: white;
}

.stButton>button {
    background-color: #38bdf8;
    color: black;
    border-radius: 12px;
    height: 50px;
    width: 100%;
    font-size: 18px;
    font-weight: bold;
}

div.stSlider {
    padding-top: 20px;
    padding-bottom: 20px;
}

</style>
""", unsafe_allow_html=True)

# ====== TITLE ======
st.title("🧠 MindGuard AI")
st.subheader("Early Mental Health Monitoring System")

# ====== MUSIC ======
try:
    audio_file = open("calm.mp3", "rb")
    audio_bytes = audio_file.read()

    st.audio(audio_bytes, format="audio/mp3")
except:
    st.warning("🎵 Add a file named calm.mp3 inside the project folder.")

# ====== SESSION STORAGE ======
if "data" not in st.session_state:
    st.session_state.data = pd.DataFrame(columns=["date", "mood"])

# ====== MOOD INPUT ======
st.markdown("## 🎯 Daily Mood Check")

mood = st.slider(
    "How do you feel today? (1 = worst, 5 = best)",
    1,
    5
)

# ====== SAVE BUTTON ======
if st.button("Save Mood"):

    new_data = pd.DataFrame({
        "date": [datetime.now()],
        "mood": [mood]
    })

    st.session_state.data = pd.concat(
        [st.session_state.data, new_data],
        ignore_index=True
    )

    st.success("✅ Mood saved successfully!")

    # ====== MOOD RESPONSES ======

    if mood == 1:

        st.error("""
⚠️ Very low mood detected.

Please avoid isolating yourself.
Try speaking with someone you trust or seeking professional support.

Take care of your sleep, hydration, and emotional safety.

Remember:
bad days do not last forever.
""")

    elif mood == 2:

        st.warning("""
😔 Low emotional state detected.

You may be emotionally exhausted today.

Try:
• Taking a break
• Listening to calming music
• Avoiding pressure
• Going outside for fresh air

Small recovery steps matter.
""")

    elif mood == 3:

        st.info("""
🙂 Neutral emotional state.

You seem emotionally balanced,
but you may still have mild stress or mental fatigue.

Maintain healthy routines and rest properly.
""")

    elif mood == 4:

        st.success("""
😊 Positive emotional state detected.

You appear emotionally stable and productive today.

Keep maintaining:
• Healthy habits
• Social connection
• Balanced routines
""")

    elif mood == 5:

        st.balloons()

        st.success("""
🔥 Excellent emotional condition detected!

You seem motivated,
energetic,
and emotionally positive today.

This is a great time to focus on:
• Creativity
• Productivity
• Personal goals
• Social interaction

Keep the momentum going!
""")

# ====== CHART ======
if not st.session_state.data.empty:

    df = st.session_state.data

    st.markdown("## 📊 Mood History")

    fig, ax = plt.subplots(figsize=(8, 4))

    ax.plot(
        df["date"],
        df["mood"],
        marker="o",
        linewidth=3
    )

    ax.set_xlabel("Time")
    ax.set_ylabel("Mood Level")

    st.pyplot(fig)

    # ====== AVERAGE ======
    average_mood = round(df["mood"].mean(), 2)

    st.markdown(f"## 📌 Average Mood: {average_mood}")

    # ====== EXTRA INSIGHT ======
    if average_mood <= 2:
        st.error("⚠️ Emotional trend is concerning over time.")

    elif average_mood >= 4:
        st.success("🌟 Emotional trend is very positive.")

    else:
        st.info("📈 Emotional trend is generally stable.")