🎬 Pelifix — Movie Recommendation System

Pelifix is an intelligent movie recommendation system built using Python and machine learning.
It analyzes movie features and provides personalized movie suggestions based on similarity and user preferences.

🚀 Features

🎯 Recommend movies based on user input

🔍 Search and match titles using fuzzy matching

🧠 Uses machine learning (KNN / cosine similarity) for recommendations

🗂️ Dataset sourced from Kaggle

🖥️ Simple and clean web interface (built with Django / Flask)

📊 Dynamic results fetched and displayed instantly

🧩 Tech Stack

Python

Pandas, NumPy, scikit-learn

TheFuzz for similarity matching

Django / Flask (depending on your framework)

HTML / CSS / JavaScript

📦 Dataset

The dataset used in this project was taken from Kaggle, containing detailed information about:

Movie titles

Genres

Ratings

Release years

Popularity metrics

⚙️ How It Works

User enters a movie title.

The system finds the closest match using fuzzy string matching.

It computes similarity between movies using machine learning (cosine similarity / KNN).

Top recommended movies are displayed to the user.

🧠 Example Recommendation

Input: Inception
Output: Interstellar, The Matrix, Shutter Island, Tenet, Looper

💡 Future Improvements

Add user login and personalized profiles

Integrate IMDb / TMDb API for real-time data

Include trailer previews and poster images

Improve recommendation accuracy with deep learning
