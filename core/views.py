from django.shortcuts import render
from core.recommender.movie_model import load_model, recommend_movies_fuzzy, df, knn, feature_matrix

# Load model once when the server starts
load_model()

def home(request):
    movies = None
    message = None  # default: no message

    if request.method == "POST":
        movie_name = request.POST.get("movie_name", "").strip()

        if not movie_name:
            message = "🎬 Please enter a movie name before searching."
        else:
            try:
                # Call the fuzzy recommender function
                recommendations = recommend_movies_fuzzy(movie_name, df, knn, feature_matrix, n=5)

                # Case 1: no match found (your fuzzy function may return a string)
                if isinstance(recommendations, str):
                    movies = None
                    message = f"❌ {recommendations} Try another movie or check spelling."

                # Case 2: valid recommendations returned
                else:
                    movies = (
                        recommendations
                        .rename(columns={
                            'IMDb Rating': 'IMDb_Rating',
                            'Duration (minutes)': 'Duration_minutes'
                        })
                        .to_dict(orient="records")
                    )
                    message = f"✅ Found similar movies to '{movie_name}'"

            except Exception as e:
                movies = None
                message = f"⚠️ Unexpected error occurred: {str(e)}"

        return render(request, "core/home.html", {"movies": movies, "message": message})

    return render(request, "core/home.html")
