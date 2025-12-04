# MovieRecommendation

# 🎬 CineMatch - AI Movie Recommendation System

![Python](https://img.shields.io/badge/Python-3.7+-blue.svg)
![Flask](https://img.shields.io/badge/Flask-2.0+-green.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)
![Status](https://img.shields.io/badge/Status-Active-success.svg)

A sophisticated movie recommendation system powered by machine learning that suggests personalized movie recommendations based on content similarity using TF-IDF vectorization and cosine similarity.

## 📸 Screenshots

### Main Interface
![CineMatch Interface](screenshots/main.png)

### Recommendation Results
![Movie Recommendations](screenshots/results.png)

## ✨ Features

- 🎯 **Content-Based Filtering**: Recommends movies based on genres, keywords, cast, director, and tagline
- 🤖 **Machine Learning Powered**: Uses TF-IDF vectorization and cosine similarity
- 🎨 **Beautiful UI**: Modern, responsive web interface with glassmorphism design
- ⚡ **Fast Performance**: Instant recommendations from a database of thousands of movies
- 🔍 **Fuzzy Matching**: Smart search that handles typos and partial movie names
- 📱 **Responsive Design**: Works seamlessly on desktop, tablet, and mobile devices
- 🌐 **RESTful API**: Well-documented API endpoints for integration

## 🛠️ Technologies Used

### Backend
- **Python 3.7+**
- **Flask** - Web framework
- **Pandas** - Data manipulation
- **Scikit-learn** - Machine learning algorithms
- **NumPy** - Numerical computations

### Frontend
- **HTML5**
- **CSS3** (Glassmorphism, Animations)
- **Vanilla JavaScript**
- **Google Fonts** (Poppins, Playfair Display)

### Machine Learning
- **TF-IDF Vectorization** - Text feature extraction
- **Cosine Similarity** - Similarity measurement

## 📋 Prerequisites

Before you begin, ensure you have the following installed:
- Python 3.7 or higher
- pip (Python package manager)
- A modern web browser (Chrome, Firefox, Safari, Edge)

## 🚀 Installation

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/movie-recommendation-system.git
cd movie-recommendation-system
```

### 2. Install Required Dependencies

```bash
pip install -r requirements.txt
```

Or install manually:

```bash
pip install flask flask-cors pandas scikit-learn numpy
```

### 3. Prepare Your Dataset

Ensure you have a `movies.csv` file in the project root with the following columns:
- `title` - Movie title
- `genres` - Movie genres
- `keywords` - Keywords describing the movie
- `tagline` - Movie tagline
- `cast` - Main cast members
- `director` - Director name

**Sample CSV format:**
```csv
title,genres,keywords,tagline,cast,director
The Dark Knight,Action Crime Drama,dc comics superhero,Why So Serious?,Christian Bale Heath Ledger,Christopher Nolan
```

## 🎮 Usage

### Starting the Backend Server

1. Navigate to the project directory
2. Run the Flask application:

```bash
python app.py
```

3. The server will start at `http://localhost:5000`

You should see:
```
============================================================
Starting Movie Recommendation System...
============================================================
Loading movie data...
Loaded 4803 movies successfully!
System initialized successfully!

============================================================
Server is ready!
API running at: http://localhost:5000
============================================================
```

### Accessing the Web Interface

1. Open `index.html` in your web browser
2. The interface will automatically connect to the Flask backend
3. Enter a movie name in the search box
4. Click "Discover Movies" or press Enter
5. View your personalized recommendations!

## 📁 Project Structure

```
movie-recommendation-system/
│
├── app.py                 # Flask backend application
├── index.html             # Frontend web interface
├── movies.csv             # Movie dataset
├── requirements.txt       # Python dependencies
├── README.md             # Project documentation
│
└── screenshots/          # Screenshots for README
    ├── main.png
    └── results.png
```

## 🔌 API Endpoints

### 1. Health Check
```http
GET /api/health
```
**Response:**
```json
{
  "status": "ready",
  "total_movies": 4803
}
```

### 2. Get All Movies
```http
GET /api/movies
```
**Response:**
```json
{
  "movies": ["The Dark Knight", "Inception", "Avatar", ...]
}
```

### 3. Get Recommendations
```http
POST /api/recommend
Content-Type: application/json

{
  "movie_name": "The Dark Knight",
  "num_recommendations": 6
}
```
**Response:**
```json
{
  "searched_movie": "The Dark Knight",
  "recommendations": [
    {
      "title": "The Dark Knight Rises",
      "similarity": 0.85,
      "genres": "Action Drama Thriller",
      "director": "Christopher Nolan",
      "cast": "Christian Bale Tom Hardy Anne Hathaway",
      "tagline": "The Legend Ends"
    },
    ...
  ]
}
```

### 4. Get Movie Details
```http
GET /api/movie/<movie_name>
```
**Response:**
```json
{
  "title": "Inception",
  "genres": "Action Science Fiction Mystery",
  "director": "Christopher Nolan",
  "cast": "Leonardo DiCaprio Joseph Gordon-Levitt",
  "tagline": "Your mind is the scene of the crime",
  "keywords": "dream subconscious"
}
```

## 🧠 How It Works

### 1. Data Preprocessing
- Loads movie dataset from CSV
- Handles missing values
- Combines multiple features (genres, keywords, tagline, cast, director) into a single text representation

### 2. Feature Extraction
- Applies TF-IDF (Term Frequency-Inverse Document Frequency) vectorization
- Converts text data into numerical feature vectors
- Captures the importance of words across the dataset

### 3. Similarity Calculation
- Computes cosine similarity between all movie pairs
- Creates a similarity matrix
- Measures how similar movies are based on their features

### 4. Recommendation Generation
- Takes user's input movie
- Finds movies with highest similarity scores
- Returns top N recommendations sorted by similarity

## 🎨 Features Breakdown

### Frontend Features
- ✨ Glassmorphism design with backdrop blur
- 🌈 Gradient animations and smooth transitions
- 💫 Floating logo animation
- 🎭 3D card hover effects
- 📊 Animated similarity progress bars
- ⚡ Ripple button effects
- 🎬 Staggered card entrance animations
- 📱 Fully responsive layout

### Backend Features
- 🔍 Fuzzy string matching for typo tolerance
- ⚡ Fast in-memory similarity computation
- 🛡️ Comprehensive error handling
- 🔄 CORS support for cross-origin requests
- 📝 Clean RESTful API design

## 🔧 Troubleshooting

### Issue: "movies.csv not found"
**Solution:** Ensure `movies.csv` is in the same directory as `app.py`

### Issue: "Port 5000 already in use"
**Solution:** Change the port in `app.py`:
```python
app.run(debug=True, host='0.0.0.0', port=5001)
```
Then update the API_URL in `index.html` to `http://localhost:5001/api`

### Issue: "CORS error in browser"
**Solution:** Install flask-cors:
```bash
pip install flask-cors
```

### Issue: Frontend shows "System Offline"
**Solution:** 
1. Verify Flask server is running
2. Check console for error messages
3. Ensure API_URL in `index.html` matches your Flask server URL

## 📊 Dataset Information

The system works with any movie dataset containing the required columns. Popular sources:
- [The Movies Dataset (Kaggle)](https://www.kaggle.com/datasets/rounakbanik/the-movies-dataset)
- [TMDB 5000 Movie Dataset](https://www.kaggle.com/datasets/tmdb/tmdb-movie-metadata)

**Minimum Required Columns:**
- `title`
- `genres`
- `keywords`
- `tagline`
- `cast`
- `director`

## 🚀 Future Enhancements

- [ ] User authentication and personalized profiles
- [ ] Rating system for recommendations
- [ ] Movie posters from TMDB API
- [ ] Advanced filters (year, rating, duration)
- [ ] Collaborative filtering integration
- [ ] Bookmark/favorite movies feature
- [ ] Social sharing capabilities
- [ ] Mobile app development
- [ ] Deployment to cloud platforms

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a new branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👨‍💻 Author

**Your Name**
- GitHub: [@yourusername](https://github.com/yourusername)
- LinkedIn: [Your LinkedIn](https://linkedin.com/in/yourprofile)
- Email: thevibhav2005@gmail.com

## 🙏 Acknowledgments

- Dataset from [Kaggle](https://www.kaggle.com/)
- Inspired by Netflix and other streaming platforms
- Thanks to the open-source community
- Scikit-learn documentation and tutorials

## 📞 Support

If you have any questions or need help, please:
- Open an issue on GitHub
- Contact me via email
- Check the troubleshooting section above

---

⭐ **If you found this project helpful, please give it a star!** ⭐

Made with ❤️ and Python

