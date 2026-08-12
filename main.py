import requests, json, sys

if not sys.argv[1] in ["popular", "playing", "upcoming", "top"]:
    print("Type a valid argument.")
    exit()

movie_mapping = {
    "popular": "popular",
    "playing": "now_playing",
    "upcoming": "popular",
    "top": "top_rated"
}


try: 
    a = requests.get(f'https://api.themoviedb.org/3/movie/{movie_mapping[f"{sys.argv[1]}"]}?api_key=2dda1858d8b9eab03e4015ce6dce193e')
except requests.exceptions.ConnectionError:
    print("Unable to connect to TMDB. Please check your internet connection.")
    exit()

movies = a.json()

for movie in movies['results']:
    print(f"Movie name: {movie['original_title']}")
    print(f"Movie release date: {movie['release_date']}")
    print(f"Rating: {movie['vote_average']} stars")
    print(f"Movie vote count: {movie['vote_count']}")
    print()