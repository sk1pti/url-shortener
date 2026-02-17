# 🔗 Simple URL Shortener

A lightweight URL shortener built with FastAPI and SQLite.

## Features

- Create short URLs
- Redirect to original URLs
- SQLite database (no setup required)
- Clean API

## Installation

```bash
git clone https://github.com/username/url-shortener.git
cd url-shortener
pip install -r requirements.txt
```

## Usage

```bash
uvicorn app.main:app --reload
```

## API Endpoints

- `POST /api/shorten` - Create short URL
- `GET /{short_code}` - Redirect to original URL

## Example

```python
import requests

# Create short URL
response = requests.post("http://localhost:8000/api/shorten", 
    json={"url": "https://example.com"})
print(response.json())
# {"short_code": "abc123", "short_url": "http://localhost:8000/abc123"}
```

## License

MIT
