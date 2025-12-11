from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

class Movie(BaseModel):
    id: int
    title: str
    director: str
    release_year: int
    rating: float

movies = []

@app.get("/movies")
def get_movies():
    return movies

@app.post("/movies")
def add_movie(movie: Movie):
    movies.append(movie)
    return movie

@app.get("/movies/{id}")
def get_movie(id: int):
    for movie in movies:
        if movie.id == id:
            return movie
    raise HTTPException(status_code=404, detail="Movie not found")

@app.delete("/movies/{id}")
def delete_movie(id: int):
    for i, movie in enumerate(movies):
        if movie.id == id:
            return movies.pop(i)
    raise HTTPException(status_code=404, detail="Movie not found")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)