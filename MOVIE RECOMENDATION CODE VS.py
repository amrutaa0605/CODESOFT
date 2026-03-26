""" Simple Movie Recommendation System
Uses content-based filtering to recommend movies based on user preferences
"""

class Movie:
    """Represents a movie with title, genres, and rating"""

    def __init__(self, movie_id, title, genres, rating):
        self.id = movie_id
        self.title = title
        self.genres = genres  # List of genres
        self.rating = rating

    def __repr__(self):
        return f"Movie({self.title}, {self.genres}, {self.rating})"


class RecommendationSystem:
    """Movie recommendation system using content-based filtering"""

    def __init__(self):
        self.movies = []

    def add_movie(self, movie):
        """Add a movie to the database"""
        self.movies.append(movie)

    def calculate_similarity(self, user_genres, movie):
        """
        Calculate similarity score between user preferences and a movie
        Score = (Number of matching genres × 10) + Movie rating
        """
        score = 0.0

        # Count matching genres
        for user_genre in user_genres:
            if user_genre.lower() in [g.lower() for g in movie.genres]:
                score += 10.0  # Add 10 points for each matching genre

        # Add movie rating as bonus
        score += movie.rating

        return score

    def recommend(self, user_genres, top_n=5):
        """Recommend top N movies based on user's favorite genres"""

        movie_scores = []

        for movie in self.movies:
            score = self.calculate_similarity(user_genres, movie)
            movie_scores.append((movie, score))

        # Sort by score (highest first)
        movie_scores.sort(key=lambda x: x[1], reverse=True)

        return movie_scores[:top_n]

    def display_recommendations(self, recommendations):
        """Display recommendations in a nice format"""

        print("\n" + "=" * 50)
        print("    MOVIE RECOMMENDATIONS FOR YOU")
        print("=" * 50)
        print("\nTop 5 Recommendations:\n")

        for i, (movie, score) in enumerate(recommendations, 1):
            if score > 0:
                print(f"{i}. {movie.title}")
                print(f"   Genres: {', '.join(movie.genres)}")
                print(f"   Rating: {movie.rating}/10")
                print(f"   Match Score: {score:.1f}\n")


def display_genres():
    """Display available genres"""
    print("\nAvailable Genres:")
    genres = ["Action", "Comedy", "Drama", "SciFi", "Horror", "Romance", "Thriller"]

    for i, genre in enumerate(genres, 1):
        print(f"{i}. {genre}")


def main():
    """Main function to run the recommendation system"""

    # Create recommendation system
    recommender = RecommendationSystem()

    # Add movies to the database
    movies_data = [
        (1, "The Matrix", ["Action", "SciFi"], 8.7),
        (2, "Inception", ["Action", "SciFi", "Thriller"], 8.8),
        (3, "The Shawshank Redemption", ["Drama"], 9.3),
        (4, "Pulp Fiction", ["Drama", "Thriller"], 8.9),
        (5, "The Dark Knight", ["Action", "Drama", "Thriller"], 9.0),
        (6, "Forrest Gump", ["Drama", "Romance"], 8.8),
        (7, "The Hangover", ["Comedy"], 7.7),
        (8, "A Quiet Place", ["Horror", "Thriller"], 7.5),
        (9, "When Harry Met Sally", ["Comedy", "Romance"], 7.6),
        (10, "Interstellar", ["SciFi", "Drama"], 8.6),
    ]

    for movie_id, title, genres, rating in movies_data:
        recommender.add_movie(Movie(movie_id, title, genres, rating))

    # Welcome message
    print("=" * 50)
    print("   WELCOME TO MOVIE RECOMMENDER SYSTEM")
    print("=" * 50)

    display_genres()

    # Get user preferences
    try:
        num_genres = int(input("\nHow many favorite genres do you have? (1-3): "))
        if num_genres < 1 or num_genres > 3:
            print("Invalid input. Setting to 1 genre.")
            num_genres = 1
    except ValueError:
        print("Invalid input. Setting to 1 genre.")
        num_genres = 1

    user_genres = []

    print("\nEnter your favorite genres:")
    for i in range(num_genres):
        genre = input(f"Genre {i + 1}: ").strip()
        user_genres.append(genre)

    # Get recommendations
    recommendations = recommender.recommend(user_genres, top_n=5)

    # Display recommendations
    recommender.display_recommendations(recommendations)

    print("=" * 50)
    print("Thank you for using Movie Recommender!")
    print("=" * 50)


if __name__ == "__main__":
    main()