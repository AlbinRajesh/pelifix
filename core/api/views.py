from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from core.recommender.movie_model import recommend_movies_fuzzy, load_model, df, knn, feature_matrix
from django.shortcuts import render

class RecommendView(APIView):
    def get(self, request):
        movie_name = request.GET.get('movie', '')
        if not movie_name:
            return Response({"error": "Please provide a movie name using ?movie=Inception"}, status=400)

        load_model()
        results = recommend_movies_fuzzy(movie_name, df, knn, feature_matrix)

        if isinstance(results, str):
            return Response({"message": results})
        else:
            return Response(results.to_dict(orient='records'))
from django.shortcuts import render

def home(request):
    return render(request, 'core/home.html')
