"""Movie data management."""

from dataclasses import dataclass
import pandas as pd


@dataclass
class Movie:
    """Movie data class."""

    id: int
    title: str
    genres: list[str]
    overview: str
    keywords: list[str]
    cast: list[str]
    director: str
    year: int
    rating: float


# Sample movie dataset for demonstration
SAMPLE_MOVIES = [
    Movie(1, "The Matrix", ["Action", "Sci-Fi"], "A computer hacker learns about the true nature of reality.", ["hacker", "virtual reality", "dystopia"], ["Keanu Reeves", "Laurence Fishburne"], "Lana Wachowski", 1999, 8.7),
    Movie(2, "Inception", ["Action", "Sci-Fi", "Thriller"], "A thief enters dreams to steal secrets.", ["dream", "heist", "subconscious"], ["Leonardo DiCaprio", "Joseph Gordon-Levitt"], "Christopher Nolan", 2010, 8.8),
    Movie(3, "The Dark Knight", ["Action", "Crime", "Drama"], "Batman faces the Joker.", ["superhero", "villain", "chaos"], ["Christian Bale", "Heath Ledger"], "Christopher Nolan", 2008, 9.0),
    Movie(4, "Interstellar", ["Adventure", "Drama", "Sci-Fi"], "A team explores space for a new home.", ["space", "time", "wormhole"], ["Matthew McConaughey", "Anne Hathaway"], "Christopher Nolan", 2014, 8.6),
    Movie(5, "Pulp Fiction", ["Crime", "Drama"], "The lives of two mob hitmen intertwine.", ["crime", "nonlinear", "violence"], ["John Travolta", "Samuel L. Jackson"], "Quentin Tarantino", 1994, 8.9),
    Movie(6, "Fight Club", ["Drama"], "An insomniac forms an underground fight club.", ["identity", "consumerism", "violence"], ["Brad Pitt", "Edward Norton"], "David Fincher", 1999, 8.8),
    Movie(7, "The Shawshank Redemption", ["Drama"], "Two imprisoned men bond over years.", ["prison", "hope", "friendship"], ["Tim Robbins", "Morgan Freeman"], "Frank Darabont", 1994, 9.3),
    Movie(8, "Forrest Gump", ["Drama", "Romance"], "A man with low IQ accomplishes great things.", ["history", "running", "destiny"], ["Tom Hanks", "Robin Wright"], "Robert Zemeckis", 1994, 8.8),
    Movie(9, "The Godfather", ["Crime", "Drama"], "The aging patriarch transfers control to his son.", ["mafia", "family", "power"], ["Marlon Brando", "Al Pacino"], "Francis Ford Coppola", 1972, 9.2),
    Movie(10, "Goodfellas", ["Biography", "Crime", "Drama"], "The story of Henry Hill and his mob associates.", ["mafia", "gangster", "true story"], ["Robert De Niro", "Ray Liotta"], "Martin Scorsese", 1990, 8.7),
    Movie(11, "The Silence of the Lambs", ["Crime", "Drama", "Thriller"], "FBI trainee seeks advice from imprisoned cannibal.", ["serial killer", "psychology", "fbi"], ["Jodie Foster", "Anthony Hopkins"], "Jonathan Demme", 1991, 8.6),
    Movie(12, "Se7en", ["Crime", "Drama", "Mystery"], "Detectives hunt a serial killer.", ["serial killer", "sins", "dark"], ["Brad Pitt", "Morgan Freeman"], "David Fincher", 1995, 8.6),
    Movie(13, "The Usual Suspects", ["Crime", "Mystery", "Thriller"], "A sole survivor tells a story to police.", ["twist", "mystery", "crime"], ["Kevin Spacey", "Gabriel Byrne"], "Bryan Singer", 1995, 8.5),
    Movie(14, "Blade Runner", ["Action", "Sci-Fi", "Thriller"], "A blade runner hunts replicants.", ["android", "dystopia", "future"], ["Harrison Ford", "Rutger Hauer"], "Ridley Scott", 1982, 8.1),
    Movie(15, "Alien", ["Horror", "Sci-Fi"], "A crew encounters a deadly alien.", ["alien", "space", "survival"], ["Sigourney Weaver", "Tom Skerritt"], "Ridley Scott", 1979, 8.5),
    Movie(16, "Aliens", ["Action", "Adventure", "Sci-Fi"], "Ripley returns to the alien planet.", ["alien", "marines", "action"], ["Sigourney Weaver", "Michael Biehn"], "James Cameron", 1986, 8.4),
    Movie(17, "Terminator 2", ["Action", "Sci-Fi"], "A terminator protects John Connor.", ["robot", "time travel", "future"], ["Arnold Schwarzenegger", "Linda Hamilton"], "James Cameron", 1991, 8.6),
    Movie(18, "Die Hard", ["Action", "Thriller"], "A cop takes on terrorists in a skyscraper.", ["terrorism", "christmas", "one man army"], ["Bruce Willis", "Alan Rickman"], "John McTiernan", 1988, 8.2),
    Movie(19, "Raiders of the Lost Ark", ["Action", "Adventure"], "Archaeologist seeks the Ark of the Covenant.", ["adventure", "archaeology", "nazis"], ["Harrison Ford", "Karen Allen"], "Steven Spielberg", 1981, 8.4),
    Movie(20, "Jurassic Park", ["Action", "Adventure", "Sci-Fi"], "Scientists visit a dinosaur theme park.", ["dinosaur", "genetics", "island"], ["Sam Neill", "Laura Dern"], "Steven Spielberg", 1993, 8.2),
    Movie(21, "The Lord of the Rings: Fellowship", ["Adventure", "Drama", "Fantasy"], "A hobbit begins a quest to destroy a ring.", ["fantasy", "quest", "ring"], ["Elijah Wood", "Ian McKellen"], "Peter Jackson", 2001, 8.8),
    Movie(22, "The Lord of the Rings: Two Towers", ["Adventure", "Drama", "Fantasy"], "The fellowship is broken and scattered.", ["fantasy", "war", "epic"], ["Elijah Wood", "Viggo Mortensen"], "Peter Jackson", 2002, 8.8),
    Movie(23, "The Lord of the Rings: Return", ["Adventure", "Drama", "Fantasy"], "The final battle for Middle-earth.", ["fantasy", "epic", "war"], ["Elijah Wood", "Viggo Mortensen"], "Peter Jackson", 2003, 9.0),
    Movie(24, "Star Wars: A New Hope", ["Action", "Adventure", "Fantasy"], "Luke Skywalker joins the Rebellion.", ["space opera", "jedi", "rebellion"], ["Mark Hamill", "Harrison Ford"], "George Lucas", 1977, 8.6),
    Movie(25, "Star Wars: Empire Strikes Back", ["Action", "Adventure", "Fantasy"], "The rebels face the Empire.", ["space opera", "vader", "jedi"], ["Mark Hamill", "Harrison Ford"], "Irvin Kershner", 1980, 8.7),
    Movie(26, "The Avengers", ["Action", "Adventure", "Sci-Fi"], "Superheroes team up to save Earth.", ["superhero", "team", "aliens"], ["Robert Downey Jr.", "Chris Evans"], "Joss Whedon", 2012, 8.0),
    Movie(27, "Iron Man", ["Action", "Adventure", "Sci-Fi"], "A billionaire builds a powered suit.", ["superhero", "technology", "origin"], ["Robert Downey Jr.", "Gwyneth Paltrow"], "Jon Favreau", 2008, 7.9),
    Movie(28, "Black Panther", ["Action", "Adventure", "Sci-Fi"], "T'Challa becomes King of Wakanda.", ["superhero", "africa", "vibranium"], ["Chadwick Boseman", "Michael B. Jordan"], "Ryan Coogler", 2018, 7.3),
    Movie(29, "Guardians of the Galaxy", ["Action", "Adventure", "Comedy"], "Misfits become heroes.", ["space", "comedy", "team"], ["Chris Pratt", "Zoe Saldana"], "James Gunn", 2014, 8.0),
    Movie(30, "Deadpool", ["Action", "Adventure", "Comedy"], "A mercenary becomes a mutant.", ["antihero", "comedy", "fourth wall"], ["Ryan Reynolds", "Morena Baccarin"], "Tim Miller", 2016, 8.0),
    Movie(31, "The Social Network", ["Biography", "Drama"], "The founding of Facebook.", ["startup", "betrayal", "technology"], ["Jesse Eisenberg", "Andrew Garfield"], "David Fincher", 2010, 7.8),
    Movie(32, "Gone Girl", ["Drama", "Mystery", "Thriller"], "A man's wife disappears on their anniversary.", ["marriage", "mystery", "media"], ["Ben Affleck", "Rosamund Pike"], "David Fincher", 2014, 8.1),
    Movie(33, "Zodiac", ["Crime", "Drama", "Mystery"], "A cartoonist becomes obsessed with a serial killer.", ["serial killer", "obsession", "true crime"], ["Jake Gyllenhaal", "Robert Downey Jr."], "David Fincher", 2007, 7.7),
    Movie(34, "No Country for Old Men", ["Crime", "Drama", "Thriller"], "A hunter finds a suitcase of cash.", ["chase", "fate", "violence"], ["Tommy Lee Jones", "Javier Bardem"], "Coen Brothers", 2007, 8.2),
    Movie(35, "There Will Be Blood", ["Drama"], "An oil prospector's rise to power.", ["oil", "greed", "ambition"], ["Daniel Day-Lewis", "Paul Dano"], "Paul Thomas Anderson", 2007, 8.2),
    Movie(36, "Whiplash", ["Drama", "Music"], "A drummer and an abusive instructor.", ["music", "obsession", "jazz"], ["Miles Teller", "J.K. Simmons"], "Damien Chazelle", 2014, 8.5),
    Movie(37, "La La Land", ["Comedy", "Drama", "Music"], "A jazz musician and actress fall in love.", ["music", "hollywood", "dreams"], ["Ryan Gosling", "Emma Stone"], "Damien Chazelle", 2016, 8.0),
    Movie(38, "Mad Max: Fury Road", ["Action", "Adventure", "Sci-Fi"], "Survivors flee across the wasteland.", ["post-apocalyptic", "chase", "cars"], ["Tom Hardy", "Charlize Theron"], "George Miller", 2015, 8.1),
    Movie(39, "John Wick", ["Action", "Crime", "Thriller"], "An ex-hitman seeks revenge.", ["assassin", "revenge", "dog"], ["Keanu Reeves", "Michael Nyqvist"], "Chad Stahelski", 2014, 7.4),
    Movie(40, "The Prestige", ["Drama", "Mystery", "Sci-Fi"], "Two magicians compete fiercely.", ["magic", "rivalry", "obsession"], ["Christian Bale", "Hugh Jackman"], "Christopher Nolan", 2006, 8.5),
    Movie(41, "Memento", ["Mystery", "Thriller"], "A man with amnesia hunts his wife's killer.", ["memory", "revenge", "nonlinear"], ["Guy Pearce", "Carrie-Anne Moss"], "Christopher Nolan", 2000, 8.4),
    Movie(42, "Dunkirk", ["Action", "Drama", "History"], "Allied soldiers evacuate from Dunkirk.", ["war", "survival", "wwii"], ["Fionn Whitehead", "Tom Hardy"], "Christopher Nolan", 2017, 7.8),
    Movie(43, "Parasite", ["Comedy", "Drama", "Thriller"], "A poor family infiltrates a rich household.", ["class", "korea", "dark comedy"], ["Song Kang-ho", "Lee Sun-kyun"], "Bong Joon-ho", 2019, 8.5),
    Movie(44, "Get Out", ["Horror", "Mystery", "Thriller"], "A black man visits his white girlfriend's family.", ["race", "horror", "sunken place"], ["Daniel Kaluuya", "Allison Williams"], "Jordan Peele", 2017, 7.7),
    Movie(45, "Knives Out", ["Comedy", "Crime", "Drama"], "A detective investigates a wealthy family.", ["mystery", "whodunit", "family"], ["Daniel Craig", "Chris Evans"], "Rian Johnson", 2019, 7.9),
    Movie(46, "Arrival", ["Drama", "Mystery", "Sci-Fi"], "A linguist communicates with aliens.", ["alien", "language", "time"], ["Amy Adams", "Jeremy Renner"], "Denis Villeneuve", 2016, 7.9),
    Movie(47, "Blade Runner 2049", ["Drama", "Mystery", "Sci-Fi"], "A new blade runner unearths a secret.", ["replicant", "dystopia", "identity"], ["Ryan Gosling", "Harrison Ford"], "Denis Villeneuve", 2017, 8.0),
    Movie(48, "Sicario", ["Action", "Crime", "Drama"], "An FBI agent joins an elite task force.", ["cartel", "border", "violence"], ["Emily Blunt", "Benicio Del Toro"], "Denis Villeneuve", 2015, 7.6),
    Movie(49, "Dune", ["Action", "Adventure", "Drama"], "Paul Atreides navigates a desert planet.", ["desert", "politics", "chosen one"], ["Timothee Chalamet", "Rebecca Ferguson"], "Denis Villeneuve", 2021, 8.0),
    Movie(50, "Everything Everywhere All at Once", ["Action", "Adventure", "Comedy"], "A woman discovers multiverse abilities.", ["multiverse", "family", "absurdist"], ["Michelle Yeoh", "Ke Huy Quan"], "Daniels", 2022, 7.8),
]


def get_movie_dataframe() -> pd.DataFrame:
    """Convert sample movies to pandas DataFrame."""
    data = []
    for movie in SAMPLE_MOVIES:
        data.append({
            "id": movie.id,
            "title": movie.title,
            "genres": "|".join(movie.genres),
            "overview": movie.overview,
            "keywords": "|".join(movie.keywords),
            "cast": "|".join(movie.cast),
            "director": movie.director,
            "year": movie.year,
            "rating": movie.rating,
        })
    return pd.DataFrame(data)


def get_movie_by_id(movie_id: int) -> Movie | None:
    """Get a movie by its ID."""
    for movie in SAMPLE_MOVIES:
        if movie.id == movie_id:
            return movie
    return None


def search_movies(query: str, limit: int = 10) -> list[Movie]:
    """Search movies by title."""
    query_lower = query.lower()
    results = []
    for movie in SAMPLE_MOVIES:
        if query_lower in movie.title.lower():
            results.append(movie)
            if len(results) >= limit:
                break
    return results


def get_movies_by_genre(genre: str, limit: int = 10) -> list[Movie]:
    """Get movies by genre."""
    genre_lower = genre.lower()
    results = []
    for movie in SAMPLE_MOVIES:
        if any(g.lower() == genre_lower for g in movie.genres):
            results.append(movie)
            if len(results) >= limit:
                break
    return results


def get_all_genres() -> list[str]:
    """Get all unique genres."""
    genres = set()
    for movie in SAMPLE_MOVIES:
        genres.update(movie.genres)
    return sorted(genres)
