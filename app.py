
import streamlit as st
import pandas as pd
import database

# Page configuration
st.set_page_config(
    page_title="Music Library Manager",
    page_icon="🎵",
    layout="wide"
)

# Initialize database
database.create_table()

# Application title
st.title("🎵 Music Library Manager")
st.caption("Your personal music collection, organized in one place.")

# Sidebar navigation
st.sidebar.title("Navigation")

menu = st.sidebar.radio(
    "Select an option",
    ["Dashboard", "Add Song", "View Songs", "Analytics"]
)

# ---------------- DASHBOARD ----------------

if menu == "Dashboard":

    st.header("Dashboard")

    total = database.get_total_songs()
    artist = database.get_frequent_artist()

    col1, col2 = st.columns(2)

    col1.metric("Total Songs", total)

    col2.metric(
        "Most Frequent Artist",
        artist[0] if artist else "No Data"
    )

    st.divider()

    st.subheader("Welcome!")
    st.write("Manage your favourite songs using the navigation menu.")


# ---------------- ADD SONG ----------------

elif menu == "Add Song":

    st.header("Add a New Song")

    with st.form("add_song_form"):

        song_title = st.text_input("Song Title")

        artist = st.text_input("Artist")

        genre = st.selectbox(
            "Genre",
            ["Pop", "Rock", "Classical", "Jazz",
             "Hip-Hop", "Electronic", "Other"]
        )

        rating = st.slider(
            "Rating",
            min_value=1.0,
            max_value=5.0,
            value=3.0,
            step=0.5
        )

        submit = st.form_submit_button("Add Song")

        if submit:

            if song_title.strip() and artist.strip():

                database.add_song(
                    song_title.strip(),
                    artist.strip(),
                    genre,
                    rating
                )

                st.success("Song added successfully!")

            else:
                st.error("Please enter both Song Title and Artist.")


# ---------------- VIEW SONGS ----------------

elif menu == "View Songs":

    st.header("Your Music Library")

    songs = database.get_songs()

    if songs:

        df = pd.DataFrame(
            songs,
            columns=[
                "Song ID",
                "Song Title",
                "Artist",
                "Genre",
                "Rating"
            ]
        )

        st.dataframe(df, use_container_width=True)

    else:

        st.info("Your music library is empty. Add some songs!")


# ---------------- ANALYTICS ----------------

elif menu == "Analytics":

    st.header("Music Library Analytics")

    artist = database.get_frequent_artist()

    if artist:

        st.subheader("Most Frequent Artist")

        st.success(
            f"{artist[0]} has {artist[1]} songs in your library."
        )

    else:

        st.info("No artist information available yet.")

    st.divider()

    st.subheader("Genre-wise Song Count")

    genre_data = database.get_genre_count()

    if genre_data:

        df = pd.DataFrame(
            genre_data,
            columns=["Genre", "Song Count"]
        )

        st.bar_chart(df.set_index("Genre"))

        st.dataframe(df, use_container_width=True)

    else:

        st.info("No genre information available yet.")
