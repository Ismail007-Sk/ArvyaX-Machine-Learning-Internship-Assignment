import streamlit as st
import pandas as pd
import numpy as np
import random
import joblib
from pathlib import Path

# -------------------------------
# Decision Engine
# -------------------------------
def decision_engine(state, intensity, stress, energy, time):
    
    # Handle missing
    if pd.isna(stress): stress = 3
    if pd.isna(energy): energy = 3
    if pd.isna(time): time = "unknown"
    
    # WHAT
    
    # High stress
    if stress >= 5:
        action = "box_breathing"
    elif stress == 4:
        action = "grounding"
    
    # Low energy
    elif energy <= 1:
        action = "rest"
    elif energy == 2:
        action = "pause"
    
    # Emotional cases
    elif state in ["anxious", "sad"] and intensity >= 4:
        action = "journaling"
    
    # Productive
    elif state == "focused" and energy >= 4 and stress <= 3:
        action = "deep_work"
    
    # Calm state
    elif state == "calm" and energy >= 3:
        action = "yoga"
    
    # Good condition
    elif energy >= 3 and stress <= 2:
        action = "movement"
    
    # Night tired
    elif time == "night" and energy <= 2:
        action = "sound_therapy"
    
    else:
        action = "light_planning"
    
    
    # WHEN
    
    if stress >= 5:
        when = "now"
    
    elif energy <= 1:
        when = "within_15_min"
    
    elif time == "night":
        if action in ["deep_work", "movement"]:
            when = "tomorrow_morning"
        elif action in ["rest", "sound_therapy"]:
            when = "tonight"
        else:
            when = "later_today"
    
    elif time in ["morning", "early_morning"]:
        if action == "deep_work":
            when = "now"
        else:
            when = "later_today"
    
    elif time == "evening":
        if action in ["rest", "yoga"]:
            when = "tonight"
        else:
            when = "later_today"
    
    else:
        when = "later_today"
    
    return action, when


# -------------------------------
# Message Generator
# -------------------------------
def generate_message(state, intensity, action, when):
    
    action_text = action.replace("_", " ")
    when_text = when.replace("_", " ")
    
    templates = [
        f"It seems like you're feeling {state}. Maybe try {action_text} {when_text}.",
        
        f"I get the sense that you're a bit {state} right now. It might help to do some {action_text} {when_text}.",
        
        f"You're feeling {state}, and that's okay. You could try {action_text} {when_text} to feel better.",
        
        f"Looks like a {state} moment. A small step like {action_text} {when_text} could really help.",
        
        f"Noticing some {state} feelings. Maybe take a pause and try {action_text} {when_text}."
    ]
    
    # intensity tone
    if intensity >= 4:
        extra = " This seems quite intense, so be kind to yourself."
    elif intensity == 3:
        extra = " It’s worth paying a bit of attention to this."
    else:
        extra = " Nothing too serious, just a gentle reset."
    
    return random.choice(templates) + extra


# -------------------------------
# Load Models
# -------------------------------
@st.cache_resource
def load_models(state_path, intensity_path):
    state_model = joblib.load(state_path)
    intensity_model = joblib.load(intensity_path)
    return state_model, intensity_model


# -------------------------------
# Navigation
# -------------------------------
if "page" not in st.session_state:
    st.session_state.page = "home"


# -------------------------------
# HOME PAGE
# -------------------------------
if st.session_state.page == "home":

    st.title("🌿 ArvyaX Machine Learning Internship Assignment")
    st.subheader("by Ismail Sk")

    st.markdown("### Choose Mode")

    col1, col2 = st.columns(2)

    with col1:
        if st.button("📝 Journal Text Model"):
            st.session_state.page = "model1"

    with col2:
        if st.button("🧠 Journal + Metadata Model"):
            st.session_state.page = "model2"


# -------------------------------
# MODEL 1 (Journal Only)
# -------------------------------
elif st.session_state.page == "model1":

    st.title("📝 Journal Text Model")

    BASE_DIR = Path(__file__).resolve().parents[0]  # 1 level up

    state_model_path = BASE_DIR/"Models"/"journal_text"/"Jpipeline_state.pkl"
    intensity_model_path = BASE_DIR/"Models"/"journal_text"/"Jpipeline_intensity.pkl"

    state_model, intensity_model = load_models(
        state_model_path,
        intensity_model_path
    )

    text = st.text_area("Journal Text")

    energy = st.selectbox("Energy Level", [1,2,3,4,5])
    stress = st.selectbox("Stress Level", [1,2,3,4,5])
    time = st.selectbox("Time of Day",
        ["morning","afternoon","evening","night","early_morning"]
    )

    if st.button("Predict"):

        input_df = pd.DataFrame({"journal_text":[text]})

        pred_state = state_model.predict(input_df)[0]
        pred_intensity = intensity_model.predict(input_df)[0]

        state_conf = state_model.predict_proba(input_df).max(axis=1)[0]
        intensity_conf = intensity_model.predict_proba(input_df).max(axis=1)[0]

        confidence = (state_conf + intensity_conf) / 2
        uncertain_flag = int(confidence < 0.6)

        action, when = decision_engine(pred_state, pred_intensity, stress, energy, time)
        message = generate_message(pred_state, pred_intensity, action, when)

        st.write("Predicted State:", pred_state)
        st.write("Predicted Intensity:", pred_intensity)
        st.write("Confidence:", round(confidence,3))
        st.write("Uncertain Flag:", uncertain_flag)
        st.write("What to do:", action)
        st.write("When to do:", when)
        st.write("Message:", message)

    if st.button("⬅ Back"):
        st.session_state.page = "home"


# -------------------------------
# MODEL 2 (Journal + Metadata)
# -------------------------------
elif st.session_state.page == "model2":

    st.title("🧠 Journal + Metadata Model")

    BASE_DIR = Path(__file__).resolve().parents[0]  # 1 level up

    state_model_path = BASE_DIR/"Models"/"journal_text_meta_data"/"JMpipeline_state.pkl"
    intensity_model_path = BASE_DIR/"Models"/"journal_text_meta_data"/"JMpipeline_intensity.pkl"

    state_model, intensity_model = load_models(
        state_model_path,
        intensity_model_path
    )

    text = st.text_area("Journal Text")

    ambience = st.selectbox("Ambience",
        ["ocean","mountain","forest","cafe","rain",None]
    )

    duration = st.number_input("Duration Minutes (Suggested: 3–35)", min_value=0)
    sleep = st.number_input("Sleep Hours (Suggested: 1–8)", min_value=0)

    energy = st.selectbox("Energy Level", [1,2,3,4,5])
    stress = st.selectbox("Stress Level", [1,2,3,4,5])

    time = st.selectbox("Time of Day",
        ["morning","afternoon","evening","night","early_morning"]
    )
  

    mood = st.selectbox("Previous Day Mood",
        ["mixed","restless","neutral","overwhelmed","calm","focused",None]
    )


    face = st.selectbox("Face Emotion",
        ["neutral_face","calm_face","none","happy_face","tense_face","tired_face"]
    )

    reflection = st.selectbox("Reflection Quality",
        ["clear","vague","conflicted",None]
    )

    if st.button("Predict"):

        input_df = pd.DataFrame({
            "journal_text":[text],
            "ambience_type":[ambience],
            "duration_min":[duration],
            "sleep_hours":[sleep],
            "energy_level":[energy],
            "stress_level":[stress],
            "time_of_day":[time],
            "previous_day_mood":[mood],
            "face_emotion_hint":[face],
            "reflection_quality":[reflection]
        })

        pred_state = state_model.predict(input_df)[0]
        pred_intensity = intensity_model.predict(input_df)[0]

        state_conf = state_model.predict_proba(input_df).max(axis=1)[0]
        intensity_conf = intensity_model.predict_proba(input_df).max(axis=1)[0]

        confidence = (state_conf + intensity_conf) / 2
        uncertain_flag = int(confidence < 0.6)

        action, when = decision_engine(pred_state, pred_intensity, stress, energy, time)
        message = generate_message(pred_state, pred_intensity, action, when)

        st.write("Predicted State:", pred_state)
        st.write("Predicted Intensity:", pred_intensity)
        st.write("Confidence:", round(confidence,3))
        st.write("Uncertain Flag:", uncertain_flag)
        st.write("What to do:", action)
        st.write("When to do:", when)
        st.write("Message:", message)

    if st.button("⬅ Back"):
        st.session_state.page = "home"