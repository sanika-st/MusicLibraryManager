
import streamlit as st
import pandas as pd
from collections import Counter
import html
import database

# ---------------------------------
# PAGE CONFIGURATION
# ---------------------------------

st.set_page_config(
    page_title="Music Library Manager",
    page_icon="🎵",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Create database table
database.create_table()

# ---------------------------------
# CUSTOM CSS - SOFT LAVENDER THEME
# ---------------------------------

st.markdown("""
<style>

/* Main background */
.stApp {
    background: #F3EFFB;
    color: #302744;
}

/* Main content spacing */
.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,
        #E6DDF5,
        #D8C9EE
    );
}

/* Sidebar text */
[data-testid="stSidebar"] * {
    color: #35234D;
}

/* Main headings */
h1, h2, h3, h4 {
    color: #49316B !important;
}

/* Paragraphs */
p {
    color: #514663;
}

/* Hero section */
.hero {
    background: linear-gradient(
        120deg,
        #B99AD9,
        #D9C5EF,
        #E9DDF7
    );
    padding: 35px;
    border-radius: 22px;
    margin-bottom: 25px;
    color: #35234D;
    box-shadow: 0 5px 18px rgba(87, 57, 120, 0.10);
}

.hero h1 {
    color: #35234D !important;
    font-size: 36px;
    margin-bottom: 8px;
}

.hero p {
    color: #49365F;
    font-size: 16px;
}

/* Statistics cards */
.stat-card {
    background: #FFFFFF;
    padding: 22px;
    border-radius: 17px;
    border: 1px solid #E5D9F2;
    box-shadow: 0 4px 12px rgba(91, 65, 120, 0.07);
    min-height: 125px;
}

.stat-title {
    color: #79688F;
    font-size: 14px;
    font-weight: 600;
}

.stat-value {
    color: #593B7D;
    font-size: 27px;
    font-weight: 700;
    margin-top: 10px;
}

/* Song cards */
.song-card {
    display: flex;
    align-items: center;
    background: #FFFFFF;
    border: 1px solid #E4D9F2;
    border-radius: 16px;
    padding: 16px;
    margin-bottom: 12px;
    box-shadow: 0 3px 10px rgba(91, 65, 120, 0.06);
}

.album-art {
    width: 65px;
    height: 65px;
    min-width: 65px;
    border-radius: 13px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 30px;
    margin-right: 17px;
}

.song-info {
    flex-grow: 1;
}

.song-info h4 {
    margin: 0;
    color: #49316B;
    font-size: 17px;
}

.song-info p {
    margin: 5px 0 0 0;
    color: #81738F;
    font-size: 13px;
}

.song-rating {
    color: #7955A6;
    font-weight: bold;
    white-space: nowrap;
}

/* Genre cards */
.genre-card {
    background: #FFFFFF;
    border: 1px solid #E5D9F2;
    padding: 20px;
    border-radius: 15px;
    text-align: center;
    box-shadow: 0 3px 10px rgba(91, 65, 120, 0.05);
}

.genre-card h3 {
    margin: 0;
    color: #694A91 !important;
}

.genre-card p {
    margin: 6px 0 0 0;
    color: #81738F;
}

/* Buttons */
.stButton > button {
    background: #8D6BB5;
    color: white;
    border: none;
    border-radius: 10px;
    padding: 9px 18px;
    font-weight: 600;
}

.stButton > button:hover {
    background: #704B9B;
    color: white;
    border: none;
}

/* Form buttons */
.stFormSubmitButton > button {
    background: #8D6BB5;
    color: white;
    border-radius: 10px;
    border: none;
}

/* Inputs */
.stTextInput input,
.stNumberInput input,
.stSelectbox div[data-baseweb="select"],
.stTextArea textarea {
    background-color: #FFFFFF;
    border-radius: 9px;
}

/* Expanders */
[data-testid="stExpander"] {
    background: #FFFFFF;
    border: 1px solid #E5D9F2;
    border-radius: 12px;
}

/* Dividers */
hr {
    border-color: #DDD0ED;
}

/* Footer */
.footer {
    text-align: center;
    color: #8B7B9D;
    padding: 25px;
    font-size: 13px;
}

</style>
""", unsafe_allow_html=True)


# ---------------------------------
# HELPER FUNCTIONS
# ---------------------------------

def safe(value):
    return html.escape(str(value))


def get_artwork(title):
    artworks = [
        ("linear-gradient(135deg,#C5A5E8,#E7D8F6)", "🎵"),
        ("linear-gradient(135deg,#A9B5E8,#D9DDF8)", "🎧"),
        ("linear-gradient(135deg,#E9B8D0,#F5D9E6)", "🎼"),
        ("linear-gradient(135deg,#B9D8D0,#DDF0E8)", "🎹"),
        ("linear-gradient(135deg,#EBC9A7,#F7E5D1)", "🎤")
    ]

    index = sum(ord(char) for char in str(title)) % len(artworks)
    return artworks[index]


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


def render_stat(title, value, emoji):
    st.markdown(f"""
    <div class="stat-card">
        <div class="stat-title">{emoji} {title}</div>
        <div class="stat-value">{safe(value)}</div>
    </div>
    """, unsafe_allow_html=True)


def get_statistics(songs):
    total = len(songs)

    artists = Counter(song[2] for song in songs)
    genres = Counter(song[3] for song in songs)

    frequent_artist = (
        artists.most_common(1)[0][0]
        if artists else "N/A"
    )

    return total, frequent_artist, genres


# ---------------------------------
# GET DATABASE RECORDS
# ---------------------------------

songs = database.get_songs()

total_songs, frequent_artist, genre_counts = get_statistics(songs)


# ---------------------------------
# SIDEBAR NAVIGATION
# ---------------------------------

st.sidebar.markdown(
    "<h1 style='font-size:27px;'>🎵 Music Library</h1>",
    unsafe_allow_html=True
)

st.sidebar.markdown("### Your personal music space")

page = st.sidebar.radio(
    "Navigation",
    [
        "🏠 Dashboard",
        "➕ Add Song",
        "🎧 View Songs",
        "📊 Analytics"
    ]
)

st.sidebar.markdown("---")

st.sidebar.markdown(
    "**Music Library Manager**"
)

st.sidebar.caption("Organize your music collection.")


# ---------------------------------
# DASHBOARD
# ---------------------------------

if page == "🏠 Dashboard":

    st.markdown("""
    <div class="hero">
        <h1>Welcome to Your Music World 🎶</h1>
        <p>
            Organize your favourite songs, discover your music
            collection and enjoy every beat.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.subheader("Your Music Overview")

    col1, col2 = st.columns(2)

    with col1:
        render_stat(
            "Total Songs",
            total_songs,
            "🎵"
        )

    with col2:
        render_stat(
            "Most Frequent Artist",
            frequent_artist,
            "🎤"
        )

    st.markdown("---")

    st.subheader("Recently Added Songs")

    if songs:
        for song in songs[-5:][::-1]:
            render_song_card(song)
    else:
        st.info("Your music library is empty. Add your first song!")

    st.markdown("---")

    st.subheader("Explore Your Library")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### ➕ Add your favourite songs")
        st.write("Grow your personal music collection.")

    with col2:
        st.markdown("### 📊 View music analytics")
        st.write("Explore your genres and artists.")


# ---------------------------------
# ADD SONG
# ---------------------------------

elif page == "➕ Add Song":

    st.markdown("""
    <div class="hero">
        <h1>🎵 Add a New Song</h1>
        <p>Add your favourite music to your personal collection.</p>
    </div>
    """, unsafe_allow_html=True)

    with st.form("add_song_form", clear_on_submit=True):

        song_title = st.text_input("Song Title")

        artist = st.text_input("Artist")

        genre_option = st.selectbox(
            "Genre",
            [
                "Pop",
                "Rock",
                "Electronic",
                "Hip-Hop",
                "Classical",
                "Jazz",
                "Romantic",
                "Other"
            ]
        )

        if genre_option == "Other":
            genre = st.text_input("Enter Genre")
        else:
            genre = genre_option

        rating = st.slider(
            "Rating",
            min_value=0.0,
            max_value=5.0,
            value=4.0,
            step=0.5
        )

        submitted = st.form_submit_button(
            "➕ Add Song"
        )

        if submitted:

            if song_title.strip() and artist.strip() and genre.strip():

                database.add_song(
                    song_title.strip(),
                    artist.strip(),
                    genre.strip(),
                    rating
                )

                st.success("Song added successfully! 🎉")
                st.rerun()

            else:
                st.error("Please fill in all the fields.")


# ---------------------------------
# VIEW SONGS
# ---------------------------------

elif page == "🎧 View Songs":

    st.markdown("""
    <div class="hero">
        <h1>🎧 Your Music Collection</h1>
        <p>Search, explore, edit and manage your songs.</p>
    </div>
    """, unsafe_allow_html=True)

    search = st.text_input(
        "🔍 Search by song title or artist",
        placeholder="Enter song or artist name..."
    )

    filtered_songs = [
        song for song in songs
        if search.lower() in str(song[1]).lower()
        or search.lower() in str(song[2]).lower()
    ]

    st.write(f"**{len(filtered_songs)} song(s) found**")

    if filtered_songs:

        for song in filtered_songs:

            render_song_card(song)

            with st.expander(f"Manage: {song[1]}"):

                st.markdown("#### Edit Song")

                with st.form(f"edit_form_{song[0]}"):

                    new_title = st.text_input(
                        "Song Title",
                        value=str(song[1]),
                        key=f"title_{song[0]}"
                    )

                    new_artist = st.text_input(
                        "Artist",
                        value=str(song[2]),
                        key=f"artist_{song[0]}"
                    )

                    new_genre = st.text_input(
                        "Genre",
                        value=str(song[3]),
                        key=f"genre_{song[0]}"
                    )

                    new_rating = st.slider(
                        "Rating",
                        min_value=0.0,
                        max_value=5.0,
                        value=float(song[4]),
                        step=0.5,
                        key=f"rating_{song[0]}"
                    )

                    update_button = st.form_submit_button(
                        "💾 Save Changes"
                    )

                    if update_button:

                        if new_title.strip() and new_artist.strip() and new_genre.strip():

                            database.update_song(
                                song[0],
                                new_title.strip(),
                                new_artist.strip(),
                                new_genre.strip(),
                                new_rating
                            )

                            st.success("Song updated successfully!")
                            st.rerun()

                        else:
                            st.error("Please fill in all fields.")

                st.markdown("---")

                st.markdown("#### Delete Song")

                with st.form(f"delete_form_{song[0]}"):

                    confirm = st.checkbox(
                        "I confirm that I want to delete this song.",
                        key=f"confirm_{song[0]}"
                    )

                    delete_button = st.form_submit_button(
                        "🗑️ Delete Song"
                    )

                    if delete_button:

                        if confirm:

                            database.delete_song(song[0])

                            st.success("Song deleted successfully!")
                            st.rerun()

                        else:
                            st.warning("Please confirm before deleting.")

    else:
        st.info("No matching songs found.")


# ---------------------------------
# ANALYTICS
# ---------------------------------

elif page == "📊 Analytics":

    st.markdown("""
    <div class="hero">
        <h1>📊 Music Analytics</h1>
        <p>Discover insights about your music collection.</p>
    </div>
    """, unsafe_allow_html=True)

    st.subheader("Collection Statistics")

    col1, col2 = st.columns(2)

    with col1:
        render_stat(
            "Total Songs",
            total_songs,
            "🎵"
        )

    with col2:
        render_stat(
            "Unique Artists",
            len(set(song[2] for song in songs)),
            "🎤"
        )

    st.markdown("---")

    st.subheader("🎼 Genre Distribution")

    if genre_counts:

        genre_data = pd.DataFrame(
            list(genre_counts.items()),
            columns=["Genre", "Number of Songs"]
        )

        genre_data = genre_data.sort_values(
            by="Number of Songs",
            ascending=False
        )

        st.bar_chart(
            genre_data.set_index("Genre")
        )

        st.dataframe(
            genre_data,
            use_container_width=True,
            hide_index=True
        )

        st.markdown("---")

        st.subheader("🎤 Artist Insights")

        artist_counts = Counter(
            song[2] for song in songs
        )

        artist_data = pd.DataFrame(
            artist_counts.most_common(),
            columns=["Artist", "Number of Songs"]
        )

        st.dataframe(
            artist_data,
            use_container_width=True,
            hide_index=True
        )

    else:
        st.info("Add songs to view analytics.")


# ---------------------------------
# FOOTER
# ---------------------------------

st.markdown("""
<div class="footer">
    🎵 Music Library Manager |
    Made with Python, Streamlit and SQLite 💜
</div>
""", unsafe_allow_html=True)
