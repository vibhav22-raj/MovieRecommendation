# Flask Backend for Movie Recommendation System
# This connects your CSV data to the web interface

# Import required libraries
from flask import Flask, request, jsonify
from flask_cors import CORS
import pandas as pd
import difflib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Create Flask app
app = Flask(__name__)
CORS(app)  # Allow requests from web interface

# Global variables to store data
movies_data = None
similarity_matrix = None
vectorizer = None

# Function to load and prepare data when server starts
def initialize_system():
    global movies_data, similarity_matrix, vectorizer
    
    print("Loading movie data...")
    
    # Step 1: Load the dataset
    try:
        movies_data = pd.read_csv('movies.csv')
        print(f"Loaded {len(movies_data)} movies successfully!")
    except FileNotFoundError:
        print("ERROR: movies.csv not found!")
        return False
    except Exception as e:
        print(f"ERROR: {e}")
        return False
    
    # Step 2: Select features
    selected_features = ['genres', 'keywords', 'tagline', 'cast', 'director']
    
    # Check if columns exist
    for feature in selected_features:
        if feature not in movies_data.columns:
            print(f"ERROR: Column '{feature}' not found!")
            return False
    
    # Step 3: Clean data - fill missing values
    for feature in selected_features:
        movies_data[feature] = movies_data[feature].fillna('')
    
    # Step 4: Combine features
    combined_features = (movies_data['genres'] + ' ' + 
                        movies_data['keywords'] + ' ' + 
                        movies_data['tagline'] + ' ' + 
                        movies_data['cast'] + ' ' + 
                        movies_data['director'])
    
    # Step 5: Create TF-IDF vectors
    vectorizer = TfidfVectorizer()
    feature_vectors = vectorizer.fit_transform(combined_features)
    
    # Step 6: Calculate similarity matrix
    similarity_matrix = cosine_similarity(feature_vectors)
    
    print("System initialized successfully!")
    return True

# API endpoint to get all movie titles
@app.route('/api/movies', methods=['GET'])
def get_movies():
    """Return list of all movie titles"""
    if movies_data is None:
        return jsonify({'error': 'System not initialized'}), 500
    
    # Get all movie titles
    titles = movies_data['title'].tolist()
    return jsonify({'movies': titles})

# API endpoint to search and get recommendations
@app.route('/api/recommend', methods=['POST'])
def recommend_movies():
    """Get movie recommendations based on input"""
    
    if movies_data is None or similarity_matrix is None:
        return jsonify({'error': 'System not initialized'}), 500
    
    # Get movie name from request
    data = request.get_json()
    movie_name = data.get('movie_name', '')
    num_recommendations = data.get('num_recommendations', 6)
    
    if not movie_name:
        return jsonify({'error': 'Movie name is required'}), 400
    
    # Get list of all titles
    list_of_all_titles = movies_data['title'].tolist()
    
    # Find close matches
    close_matches = difflib.get_close_matches(movie_name, list_of_all_titles, n=3, cutoff=0.3)
    
    if not close_matches:
        return jsonify({
            'error': f'No movie found matching "{movie_name}"',
            'suggestions': list_of_all_titles[:10]  # Return first 10 as suggestions
        }), 404
    
    # Get the best match
    matched_title = close_matches[0]
    
    # Find movie index
    if 'index' in movies_data.columns:
        movie_idx = movies_data[movies_data['title'] == matched_title]['index'].values[0]
    else:
        movie_idx = movies_data[movies_data['title'] == matched_title].index[0]
    
    # Get similarity scores
    similarity_scores = list(enumerate(similarity_matrix[movie_idx]))
    
    # Sort by similarity
    sorted_movies = sorted(similarity_scores, key=lambda x: x[1], reverse=True)
    
    # Get top recommendations (skip first one as it's the same movie)
    recommendations = []
    for i, (idx, score) in enumerate(sorted_movies[1:num_recommendations+1]):
        movie_info = movies_data.iloc[idx]
        
        recommendations.append({
            'title': movie_info['title'],
            'similarity': float(score),
            'genres': movie_info.get('genres', ''),
            'director': movie_info.get('director', ''),
            'cast': movie_info.get('cast', ''),
            'tagline': movie_info.get('tagline', ''),
            'keywords': movie_info.get('keywords', '')
        })
    
    return jsonify({
        'searched_movie': matched_title,
        'recommendations': recommendations
    })

# API endpoint to get movie details
@app.route('/api/movie/<movie_name>', methods=['GET'])
def get_movie_details(movie_name):
    """Get details of a specific movie"""
    
    if movies_data is None:
        return jsonify({'error': 'System not initialized'}), 500
    
    # Find the movie
    movie = movies_data[movies_data['title'].str.lower() == movie_name.lower()]
    
    if movie.empty:
        return jsonify({'error': 'Movie not found'}), 404
    
    movie_info = movie.iloc[0]
    
    return jsonify({
        'title': movie_info['title'],
        'genres': movie_info.get('genres', ''),
        'director': movie_info.get('director', ''),
        'cast': movie_info.get('cast', ''),
        'tagline': movie_info.get('tagline', ''),
        'keywords': movie_info.get('keywords', '')
    })

# Health check endpoint
@app.route('/api/health', methods=['GET'])
def health_check():
    """Check if system is working"""
    status = 'ready' if movies_data is not None else 'not initialized'
    return jsonify({
        'status': status,
        'total_movies': len(movies_data) if movies_data is not None else 0
    })

# Home route
@app.route('/')
def home():
    return '''
    <h1>Movie Recommendation API</h1>
    <p>API is running!</p>
    <h2>Available Endpoints:</h2>
    <ul>
        <li>GET /api/health - Check system status</li>
        <li>GET /api/movies - Get all movie titles</li>
        <li>POST /api/recommend - Get recommendations (send JSON: {"movie_name": "movie"})</li>
        <li>GET /api/movie/&lt;name&gt; - Get movie details</li>
    </ul>
    '''

# Run the Flask app
if __name__ == '__main__':
    print("="*60)
    print("Starting Movie Recommendation System...")
    print("="*60)
    
    # Initialize the recommendation system
    if initialize_system():
        print("\n" + "="*60)
        print("Server is ready!")
        print("API running at: http://localhost:5000")
        print("="*60 + "\n")
        
        # Start Flask server
        app.run(debug=True, host='0.0.0.0', port=5000)
    else:
        print("\nFailed to initialize system. Please check your movies.csv file.")