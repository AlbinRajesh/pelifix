from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from core.recommender.movie_model import recommend_movies_fuzzy, load_model, df, knn, feature_matrix
from django.shortcuts import render

class RecommendView(APIView):
    def get(self, request):
        movie_name = request.GET.get('movie', '').strip()
        if not movie_name:
            return Response(
                {"error": "Please provide a movie name using ?movie=Inception"},
                status=status.HTTP_400_BAD_REQUEST
            )

        load_model()
        results = recommend_movies_fuzzy(movie_name, df, knn, feature_matrix, n=8)

        if isinstance(results, str):
            return Response({"message": results}, status=status.HTTP_404_NOT_FOUND)

        # ✅ Rename columns to match JS expectations
        results = results.rename(columns={
            'IMDb Rating': 'IMDb_Rating',
            'MetaScore': 'MetaScore',
            'Duration (minutes)': 'Duration_minutes',
            'poster_src': 'Poster_src'  # 👈 normalize poster field name
        })

        return Response(results.to_dict(orient='records'))


def home(request):
    return render(request, 'core/home.html')
