# Basic Recommendation System using Collaborative Filtering
# To recommend movies to a user using user-based collaborative filtering.

import numpy as np
import pandas as pd

def recommend(user):
    scores = {}
    for movie in ratings.columns:
        if ratings.loc[user, movie] == 0:
            others = [u for u in ratings.index if u != user and ratings.loc[u, movie] > 0]
            w = sim.loc[user, others]
            scores[movie] = (w * ratings.loc[others, movie]).sum() / w.sum()
    return sorted(scores.items(), key=lambda kv: -kv[1])

if __name__ == "__main__":
    ratings = pd.DataFrame(
        [[5, 4, 0, 1, 0], [4, 5, 0, 0, 1], [0, 1, 5, 4, 0], [1, 0, 4, 5, 0], [5, 0, 1, 0, 4]],
        index=['Alice', 'Bob', 'Carol', 'Dave', 'Eve'],
        columns=['Avengers', 'Batman', 'Titanic', 'Notebook', 'Inception'])   # 0 = not rated

    R = ratings.values.astype(float)
    norm = np.linalg.norm(R, axis=1)
    sim = (R @ R.T) / np.outer(norm, norm)                  # cosine similarity between users
    sim = pd.DataFrame(sim, index=ratings.index, columns=ratings.index)
    print("User similarity matrix:\n", sim.round(2))


    for user in ['Alice', 'Carol']:
        print(f"\nRecommendations for {user}:")
        for movie, score in recommend(user):
            print(f'  {movie:10} predicted rating = {score:.2f}')
