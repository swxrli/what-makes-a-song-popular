# 🎵 What Makes a Song Popular?

Is it the energy? The beat you can dance to? Or just the genre?

I wanted to find out, so I explored about 114,000 Spotify tracks and built an interactive dashboard to see how a song's sound relates to its popularity.

The short answer: no single audio feature tells you much on its own.

## 🎧 Try it live

Curious how your favourite genre stacks up? Pick it, move the popularity slider and see what changes. There's nothing to install.

**[Open the dashboard](https://what-makes-a-song-popular-ibhyrbkbsgpjzqsttpz4bl.streamlit.app/)**

## What I found

- Most songs have low to moderate popularity.
- About 14% have a popularity score of zero, and only two reach 100.
- Loudness has the strongest positive correlation with popularity among the features I looked at.
- Instrumentalness has the strongest negative one.
- None of these relationships is strong.

These are correlations, not causes. Making a track louder won't necessarily make it a hit.

## The questions I asked

1. How is popularity spread across songs?
2. Which genres are the most popular on average?
3. Do danceability and energy matter?
4. Does loudness?
5. Which audio features are most closely linked to popularity?
6. How do the features relate to each other?

## Explore it yourself

Pick a genre, set a popularity range and look around. The dashboard has four tabs:

| Tab | What you'll see |
|---|---|
| 📈 Popularity | How scores are spread, and the top 10 genres |
| 🎧 Sound | Density heatmaps and trend lines for each audio feature |
| 🔗 Correlations | Which features move with popularity, and with each other |
| 🔎 Songs | The tracks themselves, searchable and downloadable as CSV |

## Run it locally

```bash
git clone https://github.com/swxrli/what-makes-a-song-popular.git
cd what-makes-a-song-popular
pip install -r requirements.txt
python -m streamlit run app.py
```

Streamlit will print a local URL. Open it in your browser.

## About the data

The cleaned dataset has 113,999 records and 20 columns, including track names, artists, genres, popularity scores and audio features.

A track can appear under more than one genre. When "All" genres is selected, the dashboard counts each track only once, so its totals will be lower than the raw record count.

## Built with

Python, Pandas and NumPy for the data work, Matplotlib and Plotly for charts, Streamlit for the app, and Jupyter Notebook for the exploration.

## Project structure

```text
what-makes-a-song-popular/
├── data/
│   └── dataset.csv
├── notebook/          # exploratory analysis
├── notes/
├── visuals/           # EDA charts
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

## What's next

- Look for nonlinear patterns that correlation misses.
- See how artist popularity and genre affect a track's popularity.
- Try machine learning models to predict popularity.
- Add more thorough statistical testing.

## About me

I'm **Swarali Tambe**, a B.Tech Data Science student. You can find more of my work on [GitHub](https://github.com/swxrli).