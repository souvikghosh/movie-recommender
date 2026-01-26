"""FastAPI application for movie recommendations."""

from fastapi import FastAPI, HTTPException, Query

from src.data.movies import (
    SAMPLE_MOVIES,
    get_movie_by_id,
    search_movies,
    get_movies_by_genre,
    get_all_genres,
    Movie,
)
from src.models.recommender import get_recommender
from src.api.schemas import (
    MovieResponse,
    SimilarMovieResponse,
    RecommendationRequest,
    RecommendedMovieResponse,
    GenreRecommendationRequest,
)

app = FastAPI(
    title="Movie Recommender API",
    description="ML-powered movie recommendation system",
    version="1.0.0",
)


def movie_to_response(movie: Movie) -> MovieResponse:
    """Convert Movie dataclass to response schema."""
    return MovieResponse(
        id=movie.id,
        title=movie.title,
        genres=movie.genres,
        overview=movie.overview,
        keywords=movie.keywords,
        cast=movie.cast,
        director=movie.director,
        year=movie.year,
        rating=movie.rating,
    )


@app.get("/")
def root():
    """Root endpoint."""
    return {"message": "Movie Recommender API", "docs": "/docs"}


@app.get("/health")
def health_check():
    """Health check endpoint."""
    return {"status": "healthy"}


@app.get("/movies", response_model=list[MovieResponse])
def list_movies(
    limit: int = Query(default=20, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
):
    """List all movies with pagination."""
    movies = SAMPLE_MOVIES[offset:offset + limit]
    return [movie_to_response(m) for m in movies]


@app.get("/movies/search", response_model=list[MovieResponse])
def search(
    q: str = Query(..., min_length=1),
    limit: int = Query(default=10, ge=1, le=50),
):
    """Search movies by title."""
    movies = search_movies(q, limit)
    return [movie_to_response(m) for m in movies]


@app.get("/movies/{movie_id}", response_model=MovieResponse)
def get_movie(movie_id: int):
    """Get movie by ID."""
    movie = get_movie_by_id(movie_id)
    if not movie:
        raise HTTPException(status_code=404, detail="Movie not found")
    return movie_to_response(movie)


@app.get("/movies/{movie_id}/similar", response_model=list[SimilarMovieResponse])
def get_similar_movies(
    movie_id: int,
    limit: int = Query(default=10, ge=1, le=50),
):
    """Get movies similar to the given movie."""
    movie = get_movie_by_id(movie_id)
    if not movie:
        raise HTTPException(status_code=404, detail="Movie not found")

    recommender = get_recommender()
    similar = recommender.get_similar_movies(movie_id, limit)

    return [
        SimilarMovieResponse(
            movie=movie_to_response(m),
            similarity=round(score, 3),
        )
        for m, score in similar
    ]


@app.get("/genres", response_model=list[str])
def list_genres():
    """List all available genres."""
    return get_all_genres()


@app.get("/genres/{genre}/movies", response_model=list[MovieResponse])
def get_genre_movies(
    genre: str,
    limit: int = Query(default=10, ge=1, le=50),
):
    """Get movies by genre."""
    movies = get_movies_by_genre(genre, limit)
    if not movies:
        raise HTTPException(status_code=404, detail="No movies found for this genre")
    return [movie_to_response(m) for m in movies]


@app.post("/recommend", response_model=list[RecommendedMovieResponse])
def get_recommendations(request: RecommendationRequest):
    """Get personalized movie recommendations based on user preferences."""
    # Validate movie IDs
    for movie_id in request.liked_movie_ids:
        if not get_movie_by_id(movie_id):
            raise HTTPException(
                status_code=400,
                detail=f"Invalid movie ID: {movie_id}",
            )

    for movie_id in request.disliked_movie_ids:
        if not get_movie_by_id(movie_id):
            raise HTTPException(
                status_code=400,
                detail=f"Invalid movie ID: {movie_id}",
            )

    recommender = get_recommender()
    recommendations = recommender.recommend_by_preferences(
        request.liked_movie_ids,
        request.disliked_movie_ids,
        request.limit,
    )

    return [
        RecommendedMovieResponse(
            movie=movie_to_response(m),
            score=round(score, 3),
        )
        for m, score in recommendations
    ]


@app.post("/recommend/genres", response_model=list[MovieResponse])
def recommend_by_genres(request: GenreRecommendationRequest):
    """Get movie recommendations by genre preferences."""
    recommender = get_recommender()
    movies = recommender.recommend_by_genre(
        request.genres,
        request.limit,
        request.exclude_ids,
    )

    if not movies:
        raise HTTPException(
            status_code=404,
            detail="No movies found matching these genres",
        )

    return [movie_to_response(m) for m in movies]
