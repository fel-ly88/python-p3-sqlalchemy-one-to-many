#!/usr/bin/env python3

from faker import Faker
import random

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from models import Game, Review

if __name__ == '__main__':
    engine = create_engine('sqlite:///one_to_many.db')
    Session = sessionmaker(bind=engine)
    session = Session()

    session.query(Game).delete()
    session.query(Review).delete()

    fake = Faker()

    genres = ['action', 'adventure', 'strategy',
        'puzzle', 'first-person shooter', 'racing']
    platforms = ['nintendo 64', 'gamecube', 'wii', 'wii u', 'switch',
        'playstation', 'playstation 2', 'playstation 3', 'playstation 4',
        'playstation 5', 'xbox', 'xbox 360', 'xbox one', 'pc']

    games = []
    for i in range(50):
        game = Game(
            title=fake.unique.name(),
            genre=random.choice(genres),
            platform=random.choice(platforms),
            price=random.randint(5, 60)
        )

        # add and commit individually to get IDs back
        session.add(game)
        session.commit()

        games.append(game)

    reviews = []
    for game in games:
        for i in range(random.randint(1,5)):
            review = Review(
                score=random.randint(0, 10),
                comment=fake.sentence(),
                game_id=game.id
            )

            reviews.append(review)
    
    session.bulk_save_objects(reviews)
    session.commit()
    session.close()




Base.metadata.create_all(engine)

Session = sessionmaker(bind=engine)
session = Session()

faker = Faker()

# Create some games
games = [Game(title=faker.word(), genre=faker.word(), platform=faker.word(), price=random.randint(10, 60)) for _ in range(5)]
session.add_all(games)
session.commit()

# Create some reviews for each game
for game in games:
    reviews = [Review(score=random.randint(1, 10), comment=faker.sentence(), game_id=game.id) for _ in range(3)]
    session.add_all(reviews)

session.commit()