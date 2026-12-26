
import streamlit as st
import pandas as pd
import database
import html
import hashlib

# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="Music Library Manager",
    page_icon="🎧",
    layout="wide",
    initial_sidebar_state="expanded"
)

database.create_table()

# ---------------- DESIGN CONFIGURATION ----------------

st.markdown("""
<style>

/* GLOBAL */

.stApp {
    background: #101116;
    color: #f5f5f7;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1450px;
}

h1, h2, h3, h4, p, label {
    color: #f5f5f7;
}

[data-testid="stHeader"] {
    background: transparent;
}

/* SIDEBAR */

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #191927, #111119);
    border-right: 1px solid #303040;
}

[data-testid="stSidebar"] .block-container {
    padding-top: 2rem;
}

.sidebar-brand {
    padding: 22px 15px;
    border-radius: 18px;
    background: linear-gradient(135deg, #7657ff, #c15cff);
    text-align: center;
    margin-bottom: 25px;
    box-shadow: 0 8px 30px #7657ff33;
}

.sidebar-brand h1 {
    color: white !important;
    font-size: 25px;
    margin: 0;
}

.sidebar-brand p {
    color: #eee5ff;
    font-size: 10px;
    letter-spacing: 2px;
    margin: 6px 0 0;
}

.sidebar-heading {
    color: #9999ad;
    font-size: 11px;
    font-weight: bold;
    letter-spacing: 2px;
    margin: 20px 0 10px;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label {
    background: #222231;
    padding: 11px 13px;
    border-radius: 11px;
    border: 1px solid #303040;
    margin-bottom: 7px;
    transition: 0.2s;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label:hover {
    background: #34334b;
    border-color: #a78bfa;
}

.sidebar-collection {
    background: linear-gradient(135deg, #29233f, #202033);
    border: 1px solid #51436d;
    border-radius: 15px;
    padding: 17px;
    margin-top: 25px;
}

.sidebar-collection h4 {
    color: #c4a7ff;
    margin: 0 0 7px;
}

.sidebar-collection h2 {
    font-size: 29px;
    margin: 0;
}

.sidebar-collection p {
    color: #b7b4c7;
    font-size: 12px;
    margin-bottom: 0;
}

/* HERO */

.hero {
    background:
        radial-gradient(circle at 85% 20%, #b85cff88, transparent 32%),
        linear-gradient(115deg, #30205e, #51318c 55%, #25224e);
    border: 1px solid #7858b7;
    padding: 38px;
    border-radius: 24px;
    margin-bottom: 30px;
    box-shadow: 0 12px 40px #00000040;
}

.hero-label {
    color: #dfcaff;
    font-size: 11px;
    font-weight: bold;
    letter-spacing: 3px;
}

.hero h1 {
    font-size: 39px;
    color: white !important;
    margin: 12px 0;
}

.hero p {
    color: #e4d9ff;
    font-size: 15px;
}

/* SECTION HEADINGS */

.section-title {
    font-size: 21px;
    font-weight: 700;
    color: #ffffff;
    margin: 25px 0 15px;
}

/* STAT CARDS */

.stat-card {
    background: linear-gradient(145deg, #242438, #191923);
    border: 1px solid #37364d;
    border-radius: 17px;
    padding: 22px;
    min-height: 135px;
    transition: 0.2s;
}

.stat-card:hover {
    transform: translateY(-4px);
    border-color: #a78bfa;
}

.stat-icon {
    font-size: 25px;
}

.stat-label {
    color: #aaa9bd;
    font-size: 13px;
    margin-top: 12px;
}

.stat-value {
    color: #ffffff;
    font-size: 27px;
    font-weight: 750;
    margin-top: 3px;
    overflow-wrap: anywhere;
}

/* GENRE CARDS */

.genre-card {
    padding: 21px;
    border-radius: 17px;
    min-height: 145px;
    border: 1px solid #ffffff25;
    margin-bottom: 12px;
    transition: 0.2s;
}

.genre-card:hover {
    transform: translateY(-4px);
}

.genre-card h2 {
    font-size: 30px;
    margin: 0;
}

.genre-card h3 {
    font-size: 18px;
    margin: 10px 0 4px;
}

.genre-card p {
    color: #eee;
    font-size: 12px;
}

/* SONG CARDS */

.song-card {
    display: flex;
    align-items: center;
    gap: 17px;
    background: linear-gradient(120deg, #252537, #1b1b28);
    border: 1px solid #37364a;
    border-radius: 16px;
    padding: 15px;
    margin-bottom: 13px;
    transition: 0.2s;
}

.song-card:hover {
    background: #302d46;
    border-color: #9275db;
    transform: translateX(3px);
}

.album-art {
    width: 68px;
    height: 68px;
    min-width: 68px;
    border-radius: 12px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 30px;
    box-shadow: 0 5px 16px #00000045;
}

.song-info {
    flex: 1;
}

.song-info h4 {
    margin: 0 0 6px;
    font-size: 16px;
    color: white;
}

.song-info p {
    color: #aaa9bd;
    margin: 0;
    font-size: 12px;
}

.song-rating {
    color: #f9c74f;
    font-weight: bold;
    white-space: nowrap;
}

/* FEATURED PANEL */

.feature-panel {
    background: linear-gradient(135deg, #24213b, #302344);
    border: 1px solid #5a477c;
    border-radius: 19px;
    padding: 23px;
    min-height: 160px;
}

.feature-panel h3 {
    color: #d5b8ff;
}

.feature-panel p {
    color: #c5bfd3;
}

/* FORMS */

[data-testid="stForm"] {
    background: linear-gradient(145deg, #222234, #191923);
    border: 1px solid #39384e;
    border-radius: 18px;
    padding: 25px;
}

[data-testid="stTextInput"] input {
    background: #29293b;
    color: white;
    border: 1px solid #48465e;
    border-radius: 10px;
}

[data-testid="stSelectbox"] div[data-baseweb="select"] > div {
    background: #29293b;
    color: white;
    border-color: #48465e;
}

[data-testid="stSlider"] {
    padding-top: 10px;
}

/* BUTTONS */

.stButton > button,
[data-testid="stFormSubmitButton"] button {
    background: linear-gradient(100deg, #8457ef, #bd60df);
    color: white;
    border: none;
    border-radius: 11px;
    padding: 10px 20px;
    font-weight: bold;
    transition: 0.2s;
}

.stButton > button:hover,
[data-testid="stFormSubmitButton"] button:hover {
    background: linear-gradient(100deg, #a17bff, #d47cf0);
    color: white;
    border: none;
}

/* METRICS AND TABLES */

[data-testid="stMetric"] {
    background: #242438;
    padding: 17px;
    border: 1px solid #39384e;
    border-radius: 14px;
}

[data-testid="stMetricValue"] {
    color: #c4a7ff;
}

[data-testid="stDataFrame"] {
    border: 1px solid #39384e;
    border-radius: 12px;
}

hr {
    border-color: #38374b;
}

/* SEARCH */

[data-testid="stTextInput"] label {
    color: #d6d1e4;
}

.stCaption {
    color: #aaa9bd;
}

/* FOOTER */

.footer {
    text-align: center;
    padding: 25px;
    color: #77778c;
    font-size: 11px;
    letter-spacing: 2px;
}

</style>
""", unsafe_allow_html=True)


# ---------------- HELPER FUNCTIONS ----------------

def safe(value):
    return html.escape(str(value))


def get_artwork(song_title):
    colors = [
        "linear-gradient(135deg,#ff6b6b,#8e44ad)",
        "linear-gradient(135deg,#00b4d8,#0077b6)",
        "linear-gradient(135deg,#f72585,#7209b7)",
        "linear-gradient(135deg,#ff9f1c,#e71d36)",
        "linear-gradient(135deg,#06d6a0,#118ab2)",
        "linear-gradient(135deg,#9b5de5,#f15bb5)"
    ]

    icons = ["🎧", "🎵", "🎹", "🎸", "🎤", "🎼"]

    index = int(hashlib.md5(
        str(song_title).encode()
    ).hexdigest(), 16) % len(colors)

    return colors[index], icons[index]


def render_song_card(song):
    title = safe(song[1])
    artist = safe(song[2])
    genre = safe(song[3])
    rating = safe(song[4])

    color, icon = get_artwork(song[1])

    st.markdown(f"""
    <div class="song-card">
        <div class="album-art" style="background:{color}">
            {icon}
        </div>
        <div class="song-info">
            <h4>{title}</h4>
            <p>🎤 {artist} &nbsp; · &nbsp; 🎼 {genre}</p>
        </div>
        <div class="song-rating">⭐ {rating}</div>
    </div>
    """, unsafe_allow_html=True)


def render_stat(icon, label, value):
    st.markdown(f"""
    <div class="stat-card">
        <div class="stat-icon">{icon}</div>
        <div class="stat-label">{label}</div>
        <div class="stat-value">{safe(value)}</div>
    </div>
    """, unsafe_allow_html=True)


# ---------------- SIDEBAR ----------------

total_songs = database.get_total_songs()

st.sidebar.markdown("""
<div class="sidebar-brand">
    <h1>🎧 MUSIC HUB</h1>
    <p>YOUR PERSONAL MUSIC SPACE</p>
</div>

<div class="sidebar-heading">YOUR WORKSPACE</div>
""", unsafe_allow_html=True)

menu = st.sidebar.radio(
    "Navigation",
    [
        "🏠 Dashboard",
        "➕ Add Song",
        "🎵 View Songs",
        "📊 Analytics"
    ],
    label_visibility="collapsed"
)

st.sidebar.markdown(f"""
<div class="sidebar-collection">
    <h4>💜 YOUR COLLECTION</h4>
    <h2>{total_songs} Songs</h2>
    <p>Your favourite music, all in one place.</p>
</div>
""", unsafe_allow_html=True)

st.sidebar.markdown("""
<div class="footer">
    MADE FOR MUSIC LOVERS
</div>
""", unsafe_allow_html=True)


# ---------------- DASHBOARD ----------------

if menu == "🏠 Dashboard":

    total = database.get_total_songs()
    artist = database.get_frequent_artist()
    genres = database.get_genre_count()
    songs = database.get_songs()

    st.markdown("""
    <div class="hero">
        <div class="hero-label">WELCOME TO YOUR MUSIC WORLD</div>
        <h1>Discover Your Sound ✨</h1>
        <p>Your songs. Your artists. Your vibe.</p>
        <p>One beautiful space for every song you love.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="section-title">Your Library Overview</div>',
                unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3)

    with c1:
        render_stat("🎵", "TOTAL SONGS", total)

    with c2:
        render_stat(
            "🎤",
            "MOST PLAYED ARTIST",
            artist[0] if artist else "No Data"
        )

    with c3:
        render_stat("🎼", "MUSIC GENRES", len(genres))

    st.markdown('<div class="section-title">Explore Your Genres</div>',
                unsafe_allow_html=True)

    if genres:

        genre_styles = [
            ("linear-gradient(135deg,#5936a5,#a65eea)", "🎹"),
            ("linear-gradient(135deg,#087e8b,#16b5a7)", "🎸"),
            ("linear-gradient(135deg,#b83280,#ee6c9e)", "🎤"),
            ("linear-gradient(135deg,#a45b15,#e6a23c)", "🎧"),
            ("linear-gradient(135deg,#185adb,#55a5ff)", "🎼")
        ]

        cols = st.columns(min(len(genres), 3))

        for i, (genre, count) in enumerate(genres):
            color, icon = genre_styles[i % len(genre_styles)]

            with cols[i % len(cols)]:
                st.markdown(f"""
                <div class="genre-card"
                     style="background:{color}">
                    <h2>{icon}</h2>
                    <h3>{safe(genre)}</h3>
                    <p>{count} SONGS IN YOUR LIBRARY</p>
                </div>
                """, unsafe_allow_html=True)

    else:
        st.info("Add songs to explore your music genres!")

    st.markdown('<div class="section-title">Recently Added Tracks</div>',
                unsafe_allow_html=True)

    if songs:
        for song in reversed(songs[-5:]):
            render_song_card(song)
    else:
        st.info("Your library is empty. Add your first song!")

    st.markdown("""
    <div class="footer">
        MUSIC IS THE LANGUAGE OF THE SOUL 🎶
    </div>
    """, unsafe_allow_html=True)


# ---------------- ADD SONG ----------------

elif menu == "➕ Add Song":

    st.markdown("""
    <div class="hero">
        <div class="hero-label">GROW YOUR COLLECTION</div>
        <h1>Add a New Track 🎶</h1>
        <p>Every great music collection starts with a song.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="section-title">Song Information</div>',
                unsafe_allow_html=True)

    st.write("Enter the details of your favourite track.")

    with st.form("add_song_form"):

        song_title = st.text_input(
            "Song Title",
            placeholder="e.g. Shape of You"
        )

        artist = st.text_input(
            "Artist Name",
            placeholder="e.g. Ed Sheeran"
        )

        genre = st.selectbox(
            "Music Genre",
            [
                "Pop",
                "Rock",
                "Classical",
                "Jazz",
                "Hip-Hop",
                "Electronic",
                "Other"
            ]
        )

        rating = st.slider(
            "Your Rating ⭐",
            min_value=1.0,
            max_value=5.0,
            value=3.0,
            step=0.5
        )

        submit = st.form_submit_button(
            "✨ Add to My Collection",
            use_container_width=True
        )

        if submit:

            if song_title.strip() and artist.strip():

                database.add_song(
                    song_title.strip(),
                    artist.strip(),
                    genre,
                    rating
                )

                st.success(
                    f"🎵 {song_title} added successfully!"
                )

                st.balloons()

            else:
                st.error("Please enter both Song Title and Artist.")

    st.markdown("""
    <div class="footer">
        EVERY SONG DESERVES A PLACE IN YOUR COLLECTION
    </div>
    """, unsafe_allow_html=True)


# ---------------- VIEW SONGS ----------------

elif menu == "🎵 View Songs":
    
    st.markdown("""
    <div class="hero">
        <div class="hero-label">YOUR PERSONAL COLLECTION</div>
        <h1>The Music Library 🎧</h1>
        <p>Browse, search and rediscover your favourite tracks.</p>
    </div>
    """, unsafe_allow_html=True)

    songs = database.get_songs()

    st.markdown(
        '<div class="section-title">All Your Tracks</div>',
        unsafe_allow_html=True
    )

    if songs:

        search = st.text_input(
            "🔍 Search your library",
            placeholder="Search by song title or artist..."
        )

        filtered_songs = [
            song for song in songs
            if search.lower() in str(song[1]).lower()
            or search.lower() in str(song[2]).lower()
        ]

        st.caption(
            f"Showing {len(filtered_songs)} of {len(songs)} songs"
        )

        if filtered_songs:

            for song in filtered_songs:

               
                render_song_card(song)

                # EDIT SONG
                with st.expander(f"✏️ Edit {song[1]}"):

                    with st.form(key=f"edit_form_{song[0]}"):

                        new_title = st.text_input(
                            "Song Title",
                            value=song[1]
                        )

                        new_artist = st.text_input(
                            "Artist",
                            value=song[2]
                        )

                        genres = [
                            "Pop", "Rock", "Hip-Hop", "Classical",
                            "Jazz", "Electronic", "Other"
                        ]

                        new_genre = st.selectbox(
                            "Genre",
                            genres,
                            index=genres.index(song[3])
                            if song[3] in genres else 0
                        )

                        new_rating = st.slider(
                            "Rating",
                            min_value=0.0,
                            max_value=5.0,
                            value=float(song[4]),
                            step=0.5
                        )

                        if st.form_submit_button("💾 Save Changes"):

                            if new_title.strip() and new_artist.strip():

                                updated = database.update_song(
                                    song[0],
                                    new_title.strip(),
                                    new_artist.strip(),
                                    new_genre,
                                    new_rating
                                )

                                if updated:
                                    st.success("Song updated successfully!")
                                    st.rerun()
                                else:
                                    st.error("Could not update song.")

                            else:
                                st.error(
                                    "Song title and artist cannot be empty."
                                )

                # DELETE SONG
                with st.expander(f"🗑️ Delete {song[1]}"):

                    st.warning(
                        f"Are you sure you want to delete "
                        f"'{song[1]}' by {song[2]}?"
                    )

                    confirm = st.checkbox(
                        "Yes, I want to delete this song",
                        key=f"confirm_delete_{song[0]}"
                    )

                    if st.button(
                        "Delete Song",
                        key=f"delete_{song[0]}",
                        disabled=not confirm
                    ):

                        deleted = database.delete_song(song[0])

                        if deleted:
                            st.success("Song deleted successfully!")
                            st.rerun()
                        else:
                            st.error("Song could not be deleted.")


# ---------------- ANALYTICS ----------------

elif menu == "📊 Analytics":

    total = database.get_total_songs()
    artist = database.get_frequent_artist()
    genre_data = database.get_genre_count()

    st.markdown("""
    <div class="hero">
        <div class="hero-label">UNDERSTAND YOUR MUSIC TASTE</div>
        <h1>Your Music Insights 📊</h1>
        <p>Explore the numbers and patterns behind your collection.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="section-title">Collection Statistics</div>',
                unsafe_allow_html=True)

    c1, c2 = st.columns(2)

    with c1:
        render_stat("🎵", "TOTAL SONGS", total)

    with c2:
        render_stat(
            "🏆",
            "TOP ARTIST",
            artist[0] if artist else "No Data"
        )

    st.markdown('<div class="section-title">Genre Distribution</div>',
                unsafe_allow_html=True)

    if genre_data:

        df = pd.DataFrame(
            genre_data,
            columns=["Genre", "Song Count"]
        )

        chart_df = df.set_index("Genre")

        st.markdown("""
        <div class="feature-panel">
            <h3>🎼 Your Music Taste</h3>
            <p>See how your collection is distributed across genres.</p>
        </div>
        """, unsafe_allow_html=True)

        st.bar_chart(
            chart_df,
            color="#a78bfa",
            height=320
        )

        st.markdown('<div class="section-title">Detailed Genre Report</div>',
                    unsafe_allow_html=True)

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

    else:
        st.info("Add songs to see your music analytics!")

    st.markdown("""
    <div class="footer">
        EVERY NUMBER TELLS A MUSICAL STORY
    </div>
    """, unsafe_allow_html=True)
