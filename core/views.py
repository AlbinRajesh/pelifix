from django.shortcuts import render
from core.recommender import movie_model

def home(request):
    if request.method == "POST":
        searched = request.POST.get("movie_name")
        recommendations = movie_model.recommend_movies_fuzzy(
            searched,
            movie_model.df,
            movie_model.knn,
            movie_model.feature_matrix
        )

        if not isinstance(recommendations, str):
            recommendations = recommendations.to_dict(orient="records")

        return render(request, "home.html", {
            "searched": searched,
            "recommendations": recommendations
        })
    
    return render(request, "home.html")