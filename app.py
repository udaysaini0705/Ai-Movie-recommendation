import pandas as pd

# Read CSV file
movies = pd.read_csv("movies.csv")

print("="*40)
print("MOVIE RECOMMENDATION SYSTEM")
print("="*40)

genre = input("Enter your favorite genre: ")

recommendations = movies[movies["Genre"].str.lower() == genre.lower()]

if not recommendations.empty:

    print("\nRecommended Movies:\n")

    for movie in recommendations["Movie"]:
        print("•", movie)

else:
    print("No movies found for this genre.")