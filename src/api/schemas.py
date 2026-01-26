"""API schemas."""

from pydantic import BaseModel, Field


class MovieResponse(BaseModel):
    """Movie response schema."""

    id: int
    title: str
    genres: list[str]
    overview: str
    keywords: list[str]
    cast: list[str]
    director: str
    year: int
    rating: float


class SimilarMovieResponse(BaseModel):
    """Similar movie with similarity score."""

    movie: MovieResponse
    similarity: float = Field(ge=0, le=1)


class RecommendationRequest(BaseModel):
    """Request for personalized recommendations."""

    liked_movie_ids: list[int] = Field(..., min_length=1)
    disliked_movie_ids: list[int] = Field(default=[])
    limit: int = Field(default=10, ge=1, le=50)


class RecommendedMovieResponse(BaseModel):
    """Recommended movie with relevance score."""

    movie: MovieResponse
    score: float = Field(ge=0)


class GenreRecommendationRequest(BaseModel):
    """Request for genre-based recommendations."""

    genres: list[str] = Field(..., min_length=1)
    limit: int = Field(default=10, ge=1, le=50)
    exclude_ids: list[int] = Field(default=[])
