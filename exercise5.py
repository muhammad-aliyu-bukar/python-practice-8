from typing import List, Optional

class Movie:
    def __init__(self, title: str):
        self.title = title
        self.ratings: List[float] = []

    def add_rating(self, rating: float):
        if 0 <= rating <= 5:
            self.ratings.append(float(rating))
        else:
            raise ValueError("Rating should be between 0 and 5")

    def average_rating(self):
        if not self.ratings:
            return 0.0
        return sum(self.ratings) / len(self.ratings)

    def __str__(self):
        return f"Movie: {self.title}, Ratings: {self.ratings}, Average = {self.average_rating():.2f}"

class Cinema:
    def __init__(self):
        self.movies: List[Movie] = []

    def add_movie(self, movie: Movie):
        self.movies.append(movie)

    def top_movie(self) -> Optional[Movie]:
        if not self.movies:
            return None
        return max(self.movies, key=lambda m: m.average_rating())

m1 = Movie("Inception"); m1.add_rating(5); m1.add_rating(4); m1.add_rating(5)
m2 = Movie("Titanic"); m2.add_rating(4); m2.add_rating(4); m2.add_rating(3)
m3 = Movie("Avatar"); m3.add_rating(5); m3.add_rating(5); m3.add_rating(4); m3.add_rating(5)
cinema = Cinema()
cinema.add_movie(m1); cinema.add_movie(m2); cinema.add_movie(m3)
for m in cinema.movies:
    print(m)
top = cinema.top_movie()
if top:
    print("\nTop movie:", top.title, "with", f"{top.average_rating():.2f}", "stars")
