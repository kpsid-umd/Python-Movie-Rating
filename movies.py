"""Identify the movies with the highest average rating based on movies.csv and ratings.csv files.
Siddharth Padithaya
Assignment: movies.py - Exercise 7, INST326
Date: 4/18/2026
"""

from argparse import ArgumentParser
import pandas as pd
import sys

def best_movies(movie_csv, rating_csv):
    """
    Finds movies based on the highest average rating from the movies.csv and ratings.csv files.
    Args:
        movie_csv (str): The csv file containing the movie data.
        rating_csv (str): The csv file containing the ratings data.
    Returns:
        Series: Returns a Series with the title and average rating of the movie.
    Side Effects:
        Reads csv files.
    """
    movies_data = pd.read_csv(movie_csv)
    ratings_data = pd.read_csv(rating_csv)
    merged_data = pd.merge(ratings_data, movies_data, left_on ='item id', right_on ='movie id', how ='inner')
    avg_ratings = merged_data.groupby('movie title')['rating'].mean()
    return avg_ratings.sort_values(ascending = False)



def parse_args(arglist):
    """ Parse command-line arguments.
    
    Args:
        arglist (list of str): a list of command-line arguments.
    
    Returns:
        namespace: the parsed command-line arguments as a namespace with
        variables movie_csv and rating_csv.
    """
    parser = ArgumentParser()
    parser.add_argument("movie_csv", help="CSV containing movie data")
    parser.add_argument("rating_csv", help="CSV containing ratings")
    return parser.parse_args(arglist)


if __name__ == "__main__":
    args = parse_args(sys.argv[1:])
    movies = best_movies(args.movie_csv, args.rating_csv)
    print(movies.head())
