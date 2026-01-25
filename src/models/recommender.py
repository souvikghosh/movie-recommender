"""Movie recommendation engine."""

import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from src.data.movies import get_movie_dataframe, get_movie_by_id, Movie, SAMPLE_MOVIES


class ContentBasedRecommender:
    """Content-based movie recommender using TF-IDF and cosine similarity."""

    def __init__(self):
        self.df = get_movie_dataframe()
        self.tfidf = TfidfVectorizer(stop_words="english")
        self.similarity_matrix = None
        self._fit()

    def _create_soup(self, row) -> str:
        """Create a combined text feature for each movie."""
        features = []

        # Add genres (weighted higher)
        genres = row["genres"].replace("|", " ") if row["genres"] else ""
        features.append(genres + " " + genres)  # Double weight

        # Add keywords
        keywords = row["keywords"].replace("|", " ") if row["keywords"] else ""
        features.append(keywords)

        # Add overview
        overview = row["overview"] if row["overview"] else ""
        features.append(overview)

        # Add director
        director = row["director"].replace(" ", "") if row["director"] else ""
        features.append(director)

        # Add cast (first actor gets more weight)
        cast = row["cast"].replace("|", " ").replace(" ", "") if row["cast"] else ""
        features.append(cast)

        return " ".join(features)

    def _fit(self):
        """Fit the model on movie data."""
        # Create combined features
        self.df["soup"] = self.df.apply(self._create_soup, axis=1)

        # Compute TF-IDF matrix
        tfidf_matrix = self.tfidf.fit_transform(self.df["soup"])

        # Compute similarity matrix
        self.similarity_matrix = cosine_similarity(tfidf_matrix, tfidf_matrix)

    def get_similar_movies(self, movie_id: int, n: int = 10) -> list[tuple[Movie, float]]:
        """Get movies similar to the given movie.

        Args:
            movie_id: ID of the movie to find similar movies for
            n: Number of recommendations to return

        Returns:
            List of (Movie, similarity_score) tuples
        """
        # Find movie index
        idx = self.df[self.df["id"] == movie_id].index
        if len(idx) == 0:
            return []
        idx = idx[0]

        # Get similarity scores
        sim_scores = list(enumerate(self.similarity_matrix[idx]))

        # Sort by similarity (descending)
        sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)

        # Get top N (excluding the movie itself)
        sim_scores = sim_scores[1:n + 1]

        # Get movie details
        results = []
        for i, score in sim_scores:
            movie_id = self.df.iloc[i]["id"]
            movie = get_movie_by_id(movie_id)
            if movie:
                results.append((movie, float(score)))

        return results

    def recommend_by_preferences(
        self,
        liked_movie_ids: list[int],
        disliked_movie_ids: list[int] | None = None,
        n: int = 10,
    ) -> list[tuple[Movie, float]]:
        """Recommend movies based on user preferences.

        Args:
            liked_movie_ids: IDs of movies the user liked
            disliked_movie_ids: IDs of movies the user disliked
            n: Number of recommendations

        Returns:
            List of (Movie, score) tuples
        """
        if not liked_movie_ids:
            return []

        disliked_movie_ids = disliked_movie_ids or []

        # Get indices for liked movies
        liked_indices = []
        for movie_id in liked_movie_ids:
            idx = self.df[self.df["id"] == movie_id].index
            if len(idx) > 0:
                liked_indices.append(idx[0])

        if not liked_indices:
            return []

        # Compute average similarity to liked movies
        scores = np.zeros(len(self.df))
        for idx in liked_indices:
            scores += self.similarity_matrix[idx]
        scores /= len(liked_indices)

        # Reduce scores for disliked movies
        for movie_id in disliked_movie_ids:
            idx = self.df[self.df["id"] == movie_id].index
            if len(idx) > 0:
                # Reduce scores for movies similar to disliked ones
                scores -= 0.3 * self.similarity_matrix[idx[0]]

        # Create (index, score) pairs
        movie_scores = list(enumerate(scores))

        # Filter out already rated movies
        rated_ids = set(liked_movie_ids + disliked_movie_ids)
        movie_scores = [
            (i, s) for i, s in movie_scores
            if self.df.iloc[i]["id"] not in rated_ids
        ]

        # Sort by score
        movie_scores = sorted(movie_scores, key=lambda x: x[1], reverse=True)[:n]

        # Convert to Movie objects
        results = []
        for i, score in movie_scores:
            movie_id = self.df.iloc[i]["id"]
            movie = get_movie_by_id(movie_id)
            if movie:
                results.append((movie, float(max(0, score))))

        return results

    def recommend_by_genre(
        self,
        genres: list[str],
        n: int = 10,
        exclude_ids: list[int] | None = None,
    ) -> list[Movie]:
        """Recommend movies by genre preference.

        Args:
            genres: List of preferred genres
            n: Number of recommendations
            exclude_ids: Movie IDs to exclude

        Returns:
            List of recommended movies
        """
        exclude_ids = set(exclude_ids or [])
        genres_lower = set(g.lower() for g in genres)

        # Score movies based on genre overlap
        scored_movies = []
        for movie in SAMPLE_MOVIES:
            if movie.id in exclude_ids:
                continue

            movie_genres = set(g.lower() for g in movie.genres)
            overlap = len(genres_lower & movie_genres)

            if overlap > 0:
                # Score based on overlap and rating
                score = overlap * 10 + movie.rating
                scored_movies.append((movie, score))

        # Sort by score
        scored_movies.sort(key=lambda x: x[1], reverse=True)

        return [movie for movie, _ in scored_movies[:n]]


class HybridRecommender:
    """Hybrid recommender combining content-based and collaborative filtering."""

    def __init__(self, content_weight: float = 0.7):
        """Initialize hybrid recommender.

        Args:
            content_weight: Weight for content-based scores (0-1)
        """
        self.content_recommender = ContentBasedRecommender()
        self.content_weight = content_weight

    def recommend(
        self,
        liked_movie_ids: list[int],
        disliked_movie_ids: list[int] | None = None,
        n: int = 10,
    ) -> list[tuple[Movie, float]]:
        """Get hybrid recommendations.

        For this demo, we primarily use content-based filtering
        since we don't have real user-user collaborative data.
        """
        return self.content_recommender.recommend_by_preferences(
            liked_movie_ids, disliked_movie_ids, n
        )


# Singleton instance
_recommender: ContentBasedRecommender | None = None


def get_recommender() -> ContentBasedRecommender:
    """Get or create the recommender instance."""
    global _recommender
    if _recommender is None:
        _recommender = ContentBasedRecommender()
    return _recommender
