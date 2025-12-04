# Movie Recommendation System
# This system recommends movies based on similarity of content features

# Import required libraries
import numpy as np
import pandas as pd
import difflib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

print("="*60)
print("Movie Recommendation System")
print("="*60)

# Step 1: Load the dataset
print("\nStep 1: Loading movie data...")
try:
    movies_data = pd.read_csv('movies.csv')
    print(f"Successfully loaded {len(movies_data)} movies")
    print(f"Columns in dataset: {list(movies_data.columns)}")
except FileNotFoundError:
    print("ERROR: movies.csv file not found!")
    print("Please make sure movies.csv is in the same folder as this script")
    input("Press Enter to exit...")
    exit()
except Exception as e:
    print(f"ERROR loading file: {e}")
    input("Press Enter to exit...")
    exit()

# Step 2: Select important features for recommendation
print("\nStep 2: Selecting features...")
selected_features = ['genres', 'keywords', 'tagline', 'cast', 'director']
print(f"Using features: {', '.join(selected_features)}")

# Check if all required columns exist
missing_columns = []
for feature in selected_features:
    if feature not in movies_data.columns:
        missing_columns.append(feature)

if missing_columns:
    print(f"\nERROR: Missing columns in CSV: {missing_columns}")
    print(f"Available columns: {list(movies_data.columns)}")
    input("Press Enter to exit...")
    exit()

# Step 3: Handle missing data - replace empty values with blank string
print("\nStep 3: Cleaning data...")
for feature in selected_features:
    movies_data[feature] = movies_data[feature].fillna('')

# Step 4: Combine all features into one text string for each movie
print("\nStep 4: Combining features...")
combined_features = (movies_data['genres'] + ' ' + 
                    movies_data['keywords'] + ' ' + 
                    movies_data['tagline'] + ' ' + 
                    movies_data['cast'] + ' ' + 
                    movies_data['director'])

# Step 5: Convert text data to numerical feature vectors using TF-IDF
print("\nStep 5: Converting text to numbers (TF-IDF)...")
vectorizer = TfidfVectorizer()
feature_vectors = vectorizer.fit_transform(combined_features)
print(f"Created feature vectors with shape: {feature_vectors.shape}")

# Step 6: Calculate similarity between all movies
print("\nStep 6: Calculating similarity between movies...")
similarity = cosine_similarity(feature_vectors)
print(f"Similarity matrix shape: {similarity.shape}")

print("\nSystem is ready!")
print("="*60)

# Step 7: Get user input
movie_name = input('\nEnter your favorite movie name: ')

# Step 8: Create a list of all movie titles
list_of_all_titles = movies_data['title'].tolist()

# Step 9: Find the closest match to user input
find_close_match = difflib.get_close_matches(movie_name, list_of_all_titles)

# Check if any match was found
if len(find_close_match) == 0:
    print(f"\nSorry! No movie found matching '{movie_name}'")
    print("Please check the spelling and try again.")
else:
    # Get the first (best) match
    close_match = find_close_match[0]
    print(f"\nShowing recommendations for: {close_match}")
    
    # Step 10: Find the index of the matched movie
    if 'index' in movies_data.columns:
        # If dataset has 'index' column, use it
        index_of_the_movie = movies_data[movies_data.title == close_match]['index'].values[0]
    else:
        # Otherwise use the dataframe index
        index_of_the_movie = movies_data[movies_data.title == close_match].index[0]
    
    print(f"Movie index: {index_of_the_movie}")
    
    # Step 11: Get similarity scores of this movie with all other movies
    similarity_score = list(enumerate(similarity[index_of_the_movie]))
    
    # Step 12: Sort movies based on similarity score (highest first)
    sorted_similar_movies = sorted(similarity_score, key=lambda x: x[1], reverse=True)
    
    # Step 13: Display recommended movies
    print("\n" + "="*60)
    print("Movies Recommended for You:")
    print("="*60)
    
    # Counter for numbering
    i = 1
    
    # Loop through sorted movies and print top 15 recommendations
    for movie in sorted_similar_movies:
        index = movie[0]  # Movie index
        score = movie[1]  # Similarity score
        
        # Get movie title from index
        title_from_index = movies_data[movies_data.index == index]['title'].values[0]
        
        # Print first 15 movies (skip the first one as it's the same movie)
        if i < 16:
            print(f"{i}. {title_from_index} (Similarity: {score:.2%})")
            i += 1

print("\n" + "="*60)
print("Thank you for using Movie Recommendation System!")
print("="*60)

# Keep window open
input("\nPress Enter to exit...")