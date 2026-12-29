from django.db import models # models = module (technically a package)

# `models` is a module in django.db
# `Model` and `CharField` are classes inside it


# SQL equivalent (roughly):
# create table players (
#     id bigserial primary key,
#     username varchar(100) unique not null
# );
class Player(models.Model):  # each Model subclass maps to a table
    # models.CharField = class, CharField(...) = instance of it
    # that instance describes the column: varchar(100), unique
    username = models.CharField(max_length=100, unique=True)


# SQL equivalent (roughly):
# create table scores (
#     player_id bigint primary key references players(id),
#     points integer not null default 0
# );
class Score(models.Model):
    # primary_key=True: player_id is the PK, so one score per player
    # CASCADE: deleting a player through Django deletes their score
    player = models.OneToOneField(Player, on_delete=models.CASCADE, primary_key=True)
    points = models.IntegerField(db_default=0)  # default lives in the DB