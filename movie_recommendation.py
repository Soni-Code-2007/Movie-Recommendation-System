import pandas as pd
import numpy as np

# Movie dataset
movies = {
    'Movie': ['Inception', 'Interstellar', 'The Dark Knight',
              'Titanic', 'Avengers: Endgame', 'The Notebook'],
    'Genre': ['Sci-Fi', 'Sci-Fi', 'Action',
              'Romance', 'Action', 'Romance'],
    'Rating': [8.8, 8.7, 9.0, 7.9, 8.4, 7.8]
}

# Create DataFrame
df = pd.DataFrame(movies)

print("Movie Dataset:")
print(df)

# User input
genre = input("\nEnter your favorite genre (Sci-Fi, Action, Romance): ")

# Filter movies by genre
recommended = df[df['Genre'].str.lower() == genre.lower()]

# Sort by rating (highest first)
recommended = recommended.sort_values(by='Rating', ascending=False)

print("\nRecommended Movies:")
if len(recommended) > 0:
    print(recommended[['Movie', 'Genre', 'Rating']])
    
    # Calculate average rating using NumPy
    avg_rating = np.mean(recommended['Rating'])
    print("\nAverage Rating of Recommended Movies:", round(avg_rating, 2))
else:
    print("No movies found for this genre.")