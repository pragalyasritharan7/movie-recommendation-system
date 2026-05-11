import pandas as pd

data = {
    "title": [
        "Inception",
        "Interstellar",
        "The Dark Knight",
        "Titanic",
        "Avengers Endgame"
    ],
    "genre": [
        "Sci-Fi",
        "Sci-Fi",
        "Action",
        "Romance",
        "Action"
    ],
    "rating": [
        4.8,
        4.9,
        4.7,
        4.5,
        4.6
    ]
}

movies = pd.DataFrame(data)

print("Movie Recommendation System")
print("\nAvailable Genres:")
print(movies["genre"].unique())

genre = input("\nEnter a genre: ")

result = movies[movies["genre"].str.lower() == genre.lower()]

if result.empty:
    print("No movies found")
else:
    print("\nRecommended Movies:")
    print(result[["title", "rating"]])