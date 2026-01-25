# Movie Recommender

An ML-powered movie recommendation system using content-based and collaborative filtering techniques.

## Features

- Content-based filtering using movie metadata (genres, keywords, cast, crew)
- Collaborative filtering using user ratings
- Hybrid recommendation combining both approaches
- REST API for serving recommendations
- Movie similarity search
- Personalized recommendations based on user preferences

## Tech Stack

- **ML/Data:** scikit-learn, pandas, numpy
- **API:** FastAPI
- **Testing:** pytest

## Installation

1. Clone the repository:
```bash
git clone https://github.com/souvikghosh/movie-recommender.git
cd movie-recommender
```

2. Create and activate virtual environment:
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Download sample movie data:
```bash
python src/data/download_data.py
```

## Usage

### Training the Model

```bash
python -m src.models.train
```

### Running the API

```bash
uvicorn src.api.main:app --reload
```

The API will be available at http://localhost:8000

### API Endpoints

- `GET /movies` - List all movies
- `GET /movies/{movie_id}` - Get movie details
- `GET /movies/{movie_id}/similar` - Get similar movies
- `GET /recommend?genres=Action,Thriller&limit=10` - Get recommendations by genre
- `POST /recommend/user` - Get personalized recommendations

## How It Works

### Content-Based Filtering

Uses TF-IDF vectorization on movie metadata (genres, keywords, overview) to compute similarity between movies. When you like a movie, it finds other movies with similar features.

### Collaborative Filtering

Analyzes user rating patterns to find users with similar tastes. Recommends movies that similar users enjoyed.

### Hybrid Approach

Combines both methods with configurable weights to provide better recommendations.

## Project Structure

```
movie-recommender/
├── src/
│   ├── api/           # FastAPI application
│   ├── models/        # ML models and training
│   └── data/          # Data loading and preprocessing
├── tests/             # Test suite
├── requirements.txt
└── README.md
```

## Testing

```bash
pytest tests/ -v
```

## License

MIT
