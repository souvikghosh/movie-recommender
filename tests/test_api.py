"""Tests for API endpoints."""

import pytest


class TestHealthEndpoints:
    """Tests for health and root endpoints."""

    def test_root(self, client):
        """Test root endpoint."""
        response = client.get("/")
        assert response.status_code == 200
        assert "message" in response.json()

    def test_health(self, client):
        """Test health endpoint."""
        response = client.get("/health")
        assert response.status_code == 200
        assert response.json()["status"] == "healthy"


class TestMovieEndpoints:
    """Tests for movie endpoints."""

    def test_list_movies(self, client):
        """Test listing movies."""
        response = client.get("/movies")
        assert response.status_code == 200
        movies = response.json()
        assert len(movies) > 0
        assert len(movies) <= 20  # Default limit

    def test_list_movies_with_limit(self, client):
        """Test listing movies with custom limit."""
        response = client.get("/movies?limit=5")
        assert response.status_code == 200
        movies = response.json()
        assert len(movies) == 5

    def test_list_movies_with_offset(self, client):
        """Test listing movies with offset."""
        response1 = client.get("/movies?limit=5")
        response2 = client.get("/movies?limit=5&offset=5")

        movies1 = response1.json()
        movies2 = response2.json()

        # Should be different movies
        ids1 = [m["id"] for m in movies1]
        ids2 = [m["id"] for m in movies2]
        assert ids1 != ids2

    def test_get_movie_exists(self, client):
        """Test getting existing movie."""
        response = client.get("/movies/1")
        assert response.status_code == 200
        movie = response.json()
        assert movie["id"] == 1
        assert movie["title"] == "The Matrix"

    def test_get_movie_not_exists(self, client):
        """Test getting non-existent movie."""
        response = client.get("/movies/9999")
        assert response.status_code == 404

    def test_search_movies(self, client):
        """Test searching movies."""
        response = client.get("/movies/search?q=matrix")
        assert response.status_code == 200
        movies = response.json()
        assert len(movies) >= 1
        assert any("Matrix" in m["title"] for m in movies)

    def test_search_movies_empty_query(self, client):
        """Test search with empty query."""
        response = client.get("/movies/search?q=")
        assert response.status_code == 422  # Validation error


class TestSimilarMovies:
    """Tests for similar movies endpoint."""

    def test_get_similar_movies(self, client):
        """Test getting similar movies."""
        response = client.get("/movies/1/similar")
        assert response.status_code == 200
        similar = response.json()
        assert len(similar) > 0
        for item in similar:
            assert "movie" in item
            assert "similarity" in item
            assert item["movie"]["id"] != 1

    def test_get_similar_movies_with_limit(self, client):
        """Test similar movies with custom limit."""
        response = client.get("/movies/1/similar?limit=3")
        assert response.status_code == 200
        similar = response.json()
        assert len(similar) == 3

    def test_get_similar_movies_not_found(self, client):
        """Test similar movies for non-existent movie."""
        response = client.get("/movies/9999/similar")
        assert response.status_code == 404


class TestGenreEndpoints:
    """Tests for genre endpoints."""

    def test_list_genres(self, client):
        """Test listing all genres."""
        response = client.get("/genres")
        assert response.status_code == 200
        genres = response.json()
        assert len(genres) > 0
        assert "Action" in genres

    def test_get_genre_movies(self, client):
        """Test getting movies by genre."""
        response = client.get("/genres/Action/movies")
        assert response.status_code == 200
        movies = response.json()
        assert len(movies) > 0
        for movie in movies:
            assert "Action" in movie["genres"]

    def test_get_genre_movies_not_found(self, client):
        """Test getting movies for non-existent genre."""
        response = client.get("/genres/NonExistentGenre/movies")
        assert response.status_code == 404


class TestRecommendations:
    """Tests for recommendation endpoints."""

    def test_get_recommendations(self, client):
        """Test getting personalized recommendations."""
        response = client.post(
            "/recommend",
            json={"liked_movie_ids": [1, 2, 3], "limit": 5},
        )
        assert response.status_code == 200
        recommendations = response.json()
        assert len(recommendations) == 5
        for rec in recommendations:
            assert "movie" in rec
            assert "score" in rec
            # Should not recommend liked movies
            assert rec["movie"]["id"] not in [1, 2, 3]

    def test_get_recommendations_with_dislikes(self, client):
        """Test recommendations with dislikes."""
        response = client.post(
            "/recommend",
            json={
                "liked_movie_ids": [1],
                "disliked_movie_ids": [5, 6],
                "limit": 5,
            },
        )
        assert response.status_code == 200
        recommendations = response.json()
        rec_ids = [r["movie"]["id"] for r in recommendations]
        assert 5 not in rec_ids
        assert 6 not in rec_ids

    def test_get_recommendations_invalid_movie(self, client):
        """Test recommendations with invalid movie ID."""
        response = client.post(
            "/recommend",
            json={"liked_movie_ids": [9999]},
        )
        assert response.status_code == 400

    def test_get_recommendations_empty_likes(self, client):
        """Test recommendations with empty likes."""
        response = client.post(
            "/recommend",
            json={"liked_movie_ids": []},
        )
        assert response.status_code == 422  # Validation error

    def test_recommend_by_genres(self, client):
        """Test genre-based recommendations."""
        response = client.post(
            "/recommend/genres",
            json={"genres": ["Action", "Sci-Fi"], "limit": 5},
        )
        assert response.status_code == 200
        movies = response.json()
        assert len(movies) <= 5
        for movie in movies:
            assert any(g in movie["genres"] for g in ["Action", "Sci-Fi"])

    def test_recommend_by_genres_with_exclusions(self, client):
        """Test genre recommendations with exclusions."""
        response = client.post(
            "/recommend/genres",
            json={
                "genres": ["Action"],
                "limit": 5,
                "exclude_ids": [1, 2, 3],
            },
        )
        assert response.status_code == 200
        movies = response.json()
        movie_ids = [m["id"] for m in movies]
        assert 1 not in movie_ids
        assert 2 not in movie_ids
        assert 3 not in movie_ids
