import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="What Makes a Song Popular?", page_icon="🎵", layout="wide")

PINK, GOLD, TEAL, BG = "#FF5D8F", "#FFB238", "#4ED8C7", "#1B1230"
SCALE = [[0, TEAL], [0.5, BG], [1, PINK]]
FEATURES = ["danceability", "energy", "loudness", "speechiness", "acousticness",
            "instrumentalness", "liveness", "valence", "tempo"]

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@400;600;800&display=swap');
h1, h2, h3, [data-testid="stMetricValue"] {font-family:'Bricolage Grotesque',sans-serif !important;}
.hero {padding:2.5rem 2rem; border-radius:24px; margin-bottom:1.5rem; color:#1B1230;
       background:linear-gradient(110deg,#FFB238,#FF5D8F);}
.hero h1 {color:#1B1230; font-size:clamp(2rem,5vw,3.8rem); font-weight:800; margin:0; padding:0;}
.hero p {font-size:1.1rem; margin:.5rem 0 0;}
[data-testid="stMetric"] {background:#281C45; padding:1rem 1.2rem; border-radius:14px;
       border-bottom:4px solid #4ED8C7;}
</style>
""", unsafe_allow_html=True)


@st.cache_data
def load_data():
    df = pd.read_csv("data/dataset.csv")
    return df.drop(columns=["Unnamed: 0"], errors="ignore").dropna()


def show(fig, height=420):
    fig.update_layout(height=height, paper_bgcolor="rgba(0,0,0,0)",
                      plot_bgcolor="rgba(0,0,0,0)", font_color="#F6F0FF",
                      margin=dict(l=10, r=10, t=50, b=10))
    st.plotly_chart(fig, width="stretch", theme=None)


df = load_data()

# ---------- Sidebar ----------
st.sidebar.title("🎛 Filters")
genre = st.sidebar.selectbox("Genre", ["All"] + sorted(df["track_genre"].unique()))
low, high = int(df["popularity"].min()), int(df["popularity"].max())
pop_range = st.sidebar.slider("Popularity range", low, high, (low, high))

in_range = df[df["popularity"].between(*pop_range)]
if genre == "All":
    # The same track can be listed under several genres: count it once
    data = in_range.drop_duplicates(subset="track_id")
else:
    data = in_range[in_range["track_genre"] == genre]

# ---------- Header ----------
st.markdown("""<div class="hero"><h1>What makes a song popular?</h1>
<p>Compare the sound of Spotify tracks with how popular they are.</p></div>""",
            unsafe_allow_html=True)

if data.empty:
    st.warning("No songs match these filters. Widen the popularity range.")
    st.stop()

c1, c2, c3, c4 = st.columns(4)
c1.metric("Songs", f"{len(data):,}")
c2.metric("Average popularity", f"{data['popularity'].mean():.1f}")
c3.metric("Average danceability", f"{data['danceability'].mean():.2f}")
c4.metric("Average energy", f"{data['energy'].mean():.2f}")

overview, sound, links, songs = st.tabs(
    ["📈 Popularity", "🎧 Sound", "🔗 Correlations", "🔎 Songs"])

# ---------- Popularity ----------
with overview:
    left, right = st.columns(2)
    with left:
        fig = px.histogram(data, x="popularity", nbins=30, title="How popularity is spread",
                           color_discrete_sequence=[GOLD])
        fig.update_layout(bargap=0.08, yaxis_title="Songs", xaxis_title="Popularity")
        show(fig)
    with right:
        # Uses every genre, so the chart stays useful when one is selected
        top = (in_range.groupby("track_genre")["popularity"].mean()
               .nlargest(10).sort_values().reset_index())
        fig = px.bar(top, x="popularity", y="track_genre", orientation="h",
                     title="Top 10 genres by average popularity",
                     labels={"popularity": "Average popularity", "track_genre": ""})
        fig.update_traces(marker_color=[PINK if g == genre else TEAL for g in top["track_genre"]])
        show(fig)

# ---------- Sound ----------
with sound:
    feature = st.selectbox("Audio feature", FEATURES, format_func=str.title)
    name = feature.title()

    left, right = st.columns(2)
    with left:
        fig = px.density_heatmap(data, x=feature, y="popularity", nbinsx=40, nbinsy=40,
                                 title=f"Where songs cluster: {name.lower()}",
                                 color_continuous_scale=[BG, "#7B3FA0", PINK, GOLD],
                                 labels={feature: name, "popularity": "Popularity"})
        show(fig)
    with right:
        bins = pd.cut(data[feature], 15)
        trend = data.groupby(bins, observed=True).agg(
            x=(feature, "mean"), popularity=("popularity", "mean"), songs=("popularity", "size"))
        fig = px.line(trend, x="x", y="popularity", markers=True, hover_data=["songs"],
                      title=f"Average popularity by {name.lower()}",
                      labels={"x": name, "popularity": "Average popularity"},
                      color_discrete_sequence=[GOLD])
        show(fig)
    st.caption("Points based on only a few songs can swing widely. Hover to see the count.")

# ---------- Correlations ----------
with links:
    if len(data) < 3:
        st.info("Select at least 3 songs to calculate correlations.")
    else:
        corr = data[FEATURES + ["popularity"]].corr()
        ranking = corr["popularity"].drop("popularity").dropna().sort_values()

        if ranking.empty:
            st.info("Popularity does not vary in this selection, so there is nothing to correlate.")
        else:
            best = ranking.abs().idxmax()
            st.info(f"**{best.title()}** has the strongest linear link with popularity "
                    f"(r = {ranking[best]:.3f}, explaining about {ranking[best] ** 2:.1%} "
                    "of the variation). Correlation is not causation.")
            fig = px.bar(x=ranking.values, y=ranking.index.str.title(), orientation="h",
                         color=ranking.values, color_continuous_scale=SCALE,
                         color_continuous_midpoint=0, title="Correlation with popularity",
                         labels={"x": "Correlation (r)", "y": "", "color": "r"})
            show(fig)

        fig = px.imshow(corr, text_auto=".2f", color_continuous_scale=SCALE,
                        zmin=-1, zmax=1, title="How the features relate to each other")
        show(fig, 650)

# ---------- Songs ----------
with songs:
    ranked = data.sort_values("popularity", ascending=False)
    st.dataframe(
        ranked, width="stretch", hide_index=True,
        column_order=["track_name", "artists", "album_name", "track_genre",
                      "popularity", "danceability", "energy"],
        column_config={
            "track_name": "Track", "artists": "Artists", "album_name": "Album",
            "track_genre": "Genre",
            "popularity": st.column_config.ProgressColumn(
                "Popularity", min_value=0, max_value=100, format="%d"),
        })
    st.download_button("⬇️ Download these songs (CSV)",
                       ranked.to_csv(index=False).encode("utf-8"),
                       "spotify_filtered_songs.csv", "text/csv")