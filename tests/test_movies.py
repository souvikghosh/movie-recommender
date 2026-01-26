"""Tests for movie data module."""

import pytest

from src.data.movies import (
    get_movie_by_id,
    search_movies,
    get_movies_by_genre,
    get_all_genres,
    get_movie_dataframe,
    SAMPLE_MOVIES,
)


class TestMovieData:
    """Tests for movie data functions."""

    def test_sample_movies_not_empty(self):
        """Test that sample movies exist."""
        assert len(SAMPLE_MOVIES) > 0
        assert len(SAMPLE_MOVIES) == 50

    def test_get_movie_by_id_exists(self):
        """Test getting existing movie."""
        movie = get_movie_by_id(1)
        assert movie is not None
        assert movie.id == 1
        assert movie.title == "The Matrix"

    def test_get_movie_by_id_not_exists(self):
        """Test getting non-existent movie."""
        movie = get_movie_by_id(9999)
        assert movie is None

    def test_search_movies_found(self):
        """Test searching for existing movies."""
        results = search_movies("matrix")
        assert len(results) == 1
        assert results[0].title == "The Matrix"

    def test_search_movies_partial_match(self):
        """Test partial title match."""
        results = search_movies("lord")
        assert len(results) == 3  # All Lord of the Rings movies

    def test_search_movies_not_found(self):
        """Test searching for non-existent movie."""
        results = search_movies("xyzabc123")
        assert len(results) == 0

    def test_search_movies_limit(self):
        """Test search with limit."""
        results = search_movies("the", limit=5)
        assert len(results) <= 5

    def test_get_movies_by_genre(self):
        """Test getting movies by genre."""
        action_movies = get_movies_by_genre("Action")
        assert len(action_movies) > 0
        for movie in action_movies:
            assert "Action" in movie.genres

    def test_get_movies_by_genre_case_insensitive(self):
        """Test genre search is case insensitive."""
        movies1 = get_movies_by_genre("action")
        movies2 = get_movies_by_genre("ACTION")
        assert len(movies1) == len(movies2)

    def test_get_all_genres(self):
        """Test getting all genres."""
        genres = get_all_genres()
        assert len(genres) > 0
        assert "Action" in genres
        assert "Drama" in genres
        assert "Sci-Fi" in genres

    def test_get_movie_dataframe(self):
        """Test DataFrame creation."""
        df = get_movie_dataframe()
        assert len(df) == len(SAMPLE_MOVIES)
        assert "id" in df.columns
        assert "title" in df.columns
        assert "genres" in df.columns

    def test_movie_has_all_fields(self):
        """Test movie objects have all required fields."""
        movie = SAMPLE_MOVIES[0]
        assert movie.id is not None
        assert movie.title is not None
        assert len(movie.genres) > 0
        assert movie.overview is not None
        assert movie.director is not None
        assert movie.year > 1900
        assert 0 <= movie.rating <= 10
