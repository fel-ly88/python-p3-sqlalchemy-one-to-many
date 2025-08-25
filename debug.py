#!/usr/bin/env python3

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from models import  engine ,Game, Review

if __name__ == '__main__':
    engine = create_engine('sqlite:///one_to_many.db')
    Session = sessionmaker(bind=engine)
    session = Session()

    import ipdb; ipdb.set_trace()

Session = sessionmaker(bind=engine)
session = Session()

# Query examples
game = session.query(Game).first()
print(game.reviews)  # access all reviews of the game

review = session.query(Review).first()
print(review.game)   # access the game for the review
