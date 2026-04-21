# Challenge 8: Create Inventory Item (Explanation)

## Problem Statement
We need to create an API endpoint that allows users to add a new Inventory item.

Each inventory item should include metadata with the following fields:
- year
- actors
- imdb_rating
- rotten_tomatoes_rating
- film_locations

---

## Step 1: Understand the Existing Structure

The project already has:
- Inventory model
- Inventory serializer
- APIView for handling requests

We will reuse these instead of creating everything from scratch.

---

## Step 2: Understand Request Data

The API will receive data like this:

```json
{
  "name": "Inception",
  "metadata": {
    "year": 2010,
    "actors": ["Leonardo DiCaprio"],
    "imdb_rating": 8.8,
    "rotten_tomatoes_rating": 87,
    "film_locations": ["USA", "UK"]
  }
}