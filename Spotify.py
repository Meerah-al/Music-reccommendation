import streamlit as st
import pandas as pd

# -------------------------------------
# 🌈 Page Configuration
# -------------------------------------
st.set_page_config(
    page_title="PulsePlay 🎵 | Mood Music Recommender",
    page_icon="🎧",
    layout="wide",
)

# -------------------------------------
# 🎨 Custom CSS Styling
# -------------------------------------
st.markdown("""
<style>
/* Background Gradient */
[data-testid="stAppViewContainer"] {
    background: linear-gradient(120deg, #a18cd1 0%, #fbc2eb 100%);
    color: #fff;
    font-family: 'Poppins', sans-serif;
}

/* Sidebar Styling */
[data-testid="stSidebar"] {
    background: rgba(255, 255, 255, 0.2);
    backdrop-filter: blur(10px);
    border-right: 2px solid rgba(255, 255, 255, 0.3);
}

/* Titles */
h1, h2, h3 {
    color: #fff !important;
    text-align: center;
    font-weight: 700;
}

/* Dataframe Container */
[data-testid="stDataFrame"] {
    background: rgba(255, 255, 255, 0.85);
    border-radius: 15px;
    padding: 15px;
    color: #000;
}

/* Card Style for Recommendations */
.recommend-card {
    background: rgba(255, 255, 255, 0.15);
    padding: 20px;
    margin: 10px 0;
    border-radius: 15px;
    box-shadow: 0 4px 15px rgba(0,0,0,0.2);
}

/* Buttons & Inputs */
button, .stSelectbox, .stSlider {
    border-radius: 10px !important;
}

/* Footer */
footer {visibility: hidden;}
</style>
""", unsafe_allow_html=True)

# -------------------------------------
# 🎵 App Header
# -------------------------------------
st.markdown("<h1 style='font-size: 50px;'>🎧 PulsePlay</h1>", unsafe_allow_html=True)
st.markdown("""
<h3>✨ Discover music that fits your vibe — powered by data, driven by your mood 🎶</h3>
""", unsafe_allow_html=True)

st.divider()

# -------------------------------------
# 📊 Load Dataset
# -------------------------------------
@st.cache_data
def load_data():
    df = pd.read_csv("spotify_tracks.csv")
    df['genre'] = df['genre'].astype(str).str.lower().str.strip()
    df['genre'] = df['genre'].str.replace('[\\[\\]\']', '', regex=True)
    return df

df = load_data()

# -------------------------------------
# 🎭 Mood Mapping
# -------------------------------------
mood_genres = {
    "Chill 🌙": ["acoustic", "chill", "ambient", "indie", "lo-fi"],
    "Happy 😄": ["pop", "dance", "funk", "soul", "reggae"],
    "Energetic ⚡": ["edm", "electronic", "rock", "metal", "house", "techno"],
    "Romantic 💕": ["rnb", "soul", "acoustic", "ballad"],
    "Sad 😢": ["acoustic", "indie", "blues", "piano", "soft-rock"],
    "Party 🎉": ["hip hop", "trap", "edm", "reggaeton", "pop"],
    "Focus 🎯": ["classical", "instrumental", "ambient", "lo-fi", "piano"]
}

# -------------------------------------
# 🎶 Recommendation Function
# -------------------------------------
def recommend_music(mood, num_recommendations=5):
    possible_genres = mood_genres.get(mood, [])
    mood_tracks = df[df['genre'].str.lower().isin(possible_genres)]

    if mood_tracks.empty:
        return pd.DataFrame()

    recommendations = mood_tracks.sort_values(by="popularity", ascending=False).head(50)
    if len(recommendations) > num_recommendations:
        return recommendations.sample(num_recommendations, random_state=42)
    return recommendations

# -------------------------------------
# 🧭 Sidebar
# -------------------------------------
st.sidebar.title("🎵 About PulsePlay")
st.sidebar.write("""
PulsePlay uses **Spotify data** to recommend songs that match your **current mood**.  
Pick your mood, adjust the number of recommendations, and vibe on! 🎧
""")

top_k = st.sidebar.slider("🎚️ Number of Recommendations", 1, 20, 5)
mood = st.selectbox("🎭 Select Your Mood", list(mood_genres.keys()))

st.divider()

# -------------------------------------
# 🚀 Generate Recommendations
# -------------------------------------
recommended_tracks = recommend_music(mood, num_recommendations=top_k)

# -------------------------------------
# 💫 Display Results
# -------------------------------------
if recommended_tracks.empty:
    st.warning(f"😕 No songs found for {mood}. Try another mood!")
else:
    st.markdown(f"<h2>🔥 Top {top_k} Tracks for {mood}</h2>", unsafe_allow_html=True)

    for _, row in recommended_tracks.iterrows():
        st.markdown(
            f"""
            <div class="recommend-card">
                <h4>🎵 {row['name']}</h4>
                <p><b>Artist:</b> {row['artists']}<br>
                <b>Genre:</b> {row['genre'].title()}<br>
                <b>Popularity:</b> {row['popularity']}</p>
            </div>
            """,
            unsafe_allow_html=True
        )

# -------------------------------------
# 🪩 Footer
# -------------------------------------
st.markdown("""
<br><hr>
<p style='text-align:center; color:white;'>
Made with 💜 by <b>Zemira Aliyu-Egberongbe</b> | Powered by Streamlit 🚀
</p>
""", unsafe_allow_html=True)