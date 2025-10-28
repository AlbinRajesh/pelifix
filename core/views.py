from django.http import JsonResponse
from django.shortcuts import render
from core.recommender.movie_model import load_model, recommend_movies_fuzzy, df, knn, feature_matrix

load_model()

def home(request):
    return render(request, 'core/home.html')

def recommend_api(request):
    query = request.GET.get("movie", "").strip()
    if not query:
        return JsonResponse({"error": "Please enter a movie name"}, status=400)

    try:
        recommendations = recommend_movies_fuzzy(query, df, knn, feature_matrix, n=5)
        if isinstance(recommendations, str):
            return JsonResponse({"error": recommendations}, status=404)

        movies = recommendations.rename(columns={
            'IMDb Rating': 'IMDb_Rating',
            'Duration (minutes)': 'Duration_minutes'
        }).to_dict(orient="records")

        return JsonResponse(movies, safe=False)

    except Exception as e:
        return JsonResponse({"error": str(e)}, status=500)
