# 🎵 Music Library Manager

A modern and interactive **Music Library Management System** developed using Python, Streamlit, and SQLite. This application allows users to manage their personal music collection through a simple and visually appealing dashboard.

## 📌 Project Overview

Music Library Manager is designed to help users maintain and organize their digital music collections. It provides features to add, view, search, update, and delete song records.

The application also provides useful insights into the music collection through dashboard statistics and genre-wise analytics.

## ✨ Features

### 🎶 Music Management
- Add new songs with title, artist, genre, and rating.
- View all songs in the music library.
- Search songs by title or artist.
- Edit existing song details.
- Delete songs with confirmation.

### 📊 Dashboard & Analytics
- Display the total number of songs.
- Identify the most frequently occurring artist.
- View genre-wise song counts.
- Visualize genre statistics using charts.
- Track music collection statistics through a dashboard.

### 🎨 User Interface
- Modern dark-themed interface.
- Purple gradient dashboard design.
- Colorful album-style song cards.
- Interactive navigation sidebar.
- Easy-to-use forms and controls.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application logic |
| Streamlit | Web application interface |
| SQLite | Database management |
| Pandas | Data handling |
| Git | Version control |
| GitHub | Source code hosting |

## 🗄️ Database Design

**Database:** `music.db`

**Table:** `songs`

| Column | Description |
|---|---|
| song_id | Unique song ID (Primary Key) |
| song_title | Name of the song |
| artist | Artist name |
| genre | Music genre |
| rating | Song rating |

## 🔄 CRUD Operations

The application implements all four CRUD operations:

| Operation | Description |
|---|---|
| Create | Add new songs to the library |
| Read | View and search stored songs |
| Update | Edit existing song information |
| Delete | Remove songs from the library |

## 📂 Project Structure

```text
MusicLibraryManager/
│
├── app.py              # Streamlit application
├── database.py         # SQLite database operations
├── requirements.txt    # Project dependencies
├── README.md           # Project documentation
├── .gitignore          # Git ignored files
│
└── music.db            # Local SQLite database (generated locally)
```

## 🚀 How to Run the Project

### 1. Clone the repository

```bash
git clone https://github.com/sanika-st/MusicLibraryManager.git
```

### 2. Navigate to the project folder

```bash
cd MusicLibraryManager
```

### 3. Create a virtual environment

```bash
python3 -m venv venv
```

### 4. Activate the virtual environment

```bash
source venv/bin/activate
```

### 5. Install