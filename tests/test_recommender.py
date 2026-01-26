"""Tests for recommendation engine."""

import pytest

from src.models.recommender import (
    ContentBasedRecommender,
    HybridRecommender,
    get_recommender,
)


class TestContentBasedRecommender:
    """Tests for content-based recommender."""

    @pytest.fixture
    def recommender(self):
        """Create recommender instance."""
        return ContentBasedRecommender()

    def test_initialization(self, recommender):
        """Test recommender initializes correctly."""
        assert recommender.df is not None
        assert recommender.similarity_matrix is not None
        assert len(recommender.df) > 0

    def test_get_similar_movies(self, recommender):
        """Test getting similar movies."""
        # The Matrix (id=1) should be similar to other sci-fi/action movies
        similar = recommender.get_similar_movies(1, n=5)
        assert len(similar) == 5
        for movie, score in similar:
            assert movie.id != 1  # Should not include the original
            assert 0 <= score <= 1

    def test_get_similar_movies_invalid_id(self, recommender):
        """Test getting similar movies for invalid ID."""
        similar = recommender.get_similar_movies(9999)
        assert len(similar) == 0

    def test_similar_movies_content_relevance(self, recommender):
        """Test that similar movies are actually relevant."""
        # The Matrix should have sci-fi movies as similar
        similar = recommender.get_similar_movies(1, n=10)
        similar_titles = [m.title for m, _ in similar]

        # Should include other sci-fi movies
        sci_fi_count = sum(
            1 for m, _ in similar
            if any(g in ["Sci-Fi", "Action"] for g in m.genres)
        )
        assert sci_fi_count >= 5  # At least half should be sci-fi/action

    def test_recommend_by_preferences(self, recommender):
        """Test personalized recommendations."""
        # Like some sci-fi movies
        liked = [1, 2, 4]  # Matrix, Inception, Interstellar
        recommendations = recommender.recommend_by_preferences(liked, n=5)

        assert len(recommendations) == 5
        for movie, score in recommendations:
            assert movie.id not in liked  # Should not recommend already liked
            assert score >= 0

    def test_recommend_by_preferences_with_dislikes(self, recommender):
        """Test recommendations with dislikes."""
        liked = [1]  # Matrix
        disliked = [5, 6]  # Pulp Fiction, Fight Club

        recommendations = recommender.recommend_by_preferences(
            liked, disliked, n=5
        )

        assert len(recommendations) == 5
        rec_ids = [m.id for m, _ in recommendations]
        assert 1 not in rec_ids
        assert 5 not in rec_ids
        assert 6 not in rec_ids

    def test_recommend_by_preferences_empty_likes(self, recommender):
        """Test recommendations with empty likes."""
        recommendations = recommender.recommend_by_preferences([])
        assert len(recommendations) == 0

    def test_recommend_by_genre(self, recommender):
        """Test genre-based recommendations."""
        recommendations = recommender.recommend_by_genre(["Action", "Sci-Fi"], n=10)

        assert len(recommendations) <= 10
        for movie in recommendations:
            # All should have at least one of the genres
            assert any(g in movie.genres for g in ["Action", "Sci-Fi"])

    def test_recommend_by_genre_exclude_ids(self, recommender):
        """Test genre recommendations with exclusions."""
        exclude = [1, 2, 3]
        recommendations = recommender.recommend_by_genre(
            ["Action"], n=5, exclude_ids=exclude
        )

        rec_ids = [m.id for m in recommendations]
        for exclude_id in exclude:
            assert exclude_id not in rec_ids


class TestHybridRecommender:
    """Tests for hybrid recommender."""

    def test_initialization(self):
        """Test hybrid recommender initializes."""
        recommender = HybridRecommender()
        assert recommender.content_recommender is not None

    def test_recommend(self):
        """Test hybrid recommendations."""
        recommender = HybridRecommender()
        recommendations = recommender.recommend([1, 2], n=5)
        assert len(recommendations) == 5


class TestGetRecommender:
    """Tests for recommender singleton."""

    def test_get_recommender_returns_instance(self):
        """Test get_recommender returns an instance."""
        recommender = get_recommender()
        assert recommender is not None
        assert isinstance(recommender, ContentBasedRecommender)

    def test_get_recommender_singleton(self):
        """Test get_recommender returns same instance."""
        r1 = get_recommender()
        r2 = get_recommender()
        assert r1 is r2
