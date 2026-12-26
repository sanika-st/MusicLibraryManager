# 🎵 Music Library Manager

A simple and interactive music library management application developed using Python, Streamlit, and SQLite.

## 📌 Project Overview

Music Library Manager allows users to maintain a digital collection of songs. Users can add songs, view their music collection, and analyse their library based on artists and genres.

## ✨ Features

- Add new songs with title, artist, genre, and rating.
- View all stored songs.
- Display the total number of songs.
- Identify the most frequent artist.
- View genre-wise song counts.
- Visualize genre statistics using a bar chart.

## 🛠️ Technologies Used

- Python
- Streamlit
- SQLite
- Pandas
- Git and GitHub

## 🗄️ Database Design

**Database:** `music.db`

**Table:** `songs`

| Column | Description |
|---|---|
| song_id | Unique song ID |
| song_title | Name of the song |
| artist | Artist name |
| genre | Music genre |
| rating | Song rating |

## 🚀 How to Run the Project

1. Clone the repository:

   ```bash
   git clone https://github.com/sanika-st/MusicLibraryManager.git
   ```

2. Navigate to the project folder:

   ```bash
   cd MusicLibraryManager
   ```

3. Create a virtual environment:

   ```bash
   python3 -m venv venv
   ```

4. Activate the environment:

   ```bash
   source venv/bin/activate
   ```

5. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

6. Run the application:

   ```bash
   streamlit run app.py
   ```

## 👩‍💻 Author

**Sanika S T**

## 📂 GitHub Repository

https://github.com/sanika-st/MusicLibraryManager