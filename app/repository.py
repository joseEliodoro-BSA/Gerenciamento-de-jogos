import redis
from app.game import Game

class Repository:
    # redis_client = redis.Redis(host="localhost", port=6379, db=0)
    redis_client = redis.Redis(host="host.docker.internal", port=6379, db=0)

    def find_keys(self):
        return self.redis_client.keys()

    def find_all_game(self):
        games = {}
        for key in self.redis_client.keys("*"):
            games[key] = self.redis_client.hgetall(key)
        return games

    def find_game(self, nome: str):
        games = {}
        for key in self.redis_client.keys("*"):
            game = self.redis_client.hgetall(key)
            if nome.encode() in game.get(b"nome"):
                games[key] = game
        return games
    
    def find_id_game(self, id: str):
        game = self.redis_client.hgetall(id)
        return {k.decode() : v.decode() for k, v in game.items()}

    def save_game(self, game: Game):
        self.redis_client.hset(game.id, mapping=game.model_dump())
        return self.redis_client.hgetall(game.id)
    
    def delete_game(self, key: str):
        return self.redis_client.delete(key)
        

repository = Repository()