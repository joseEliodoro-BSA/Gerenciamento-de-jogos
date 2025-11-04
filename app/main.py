from fastapi import FastAPI, HTTPException
from app.repository import repository
from app.game import GameSchema, GameUpdateSchema, Game
from datetime import datetime
from typing import Dict
from uuid import uuid4

app = FastAPI()

@app.get("/")
def init_project():
    return {"status": 200}

@app.post("/game")
def save_game(gameDto: GameSchema):
    game = Game.model_construct(**{"id": str(uuid4()) ,**gameDto.model_dump()})
    return repository.save_game(game)

@app.get("/games", response_model=Dict)
def find_all_games():
    games = repository.find_all_game()
    if(games):
        return games
    raise HTTPException(404, "Nenhum jogo encontrado")

@app.get("/games/{nome}", response_model=Dict)
def find_game(nome: str):
    game = repository.find_game(nome)
    if(game):
        return game
    raise HTTPException(404, "Nenhum jogo encontrado")

@app.patch("/game/{id}")
def update_game(id: str, gameDto: GameUpdateSchema):
    
    game_old = repository.find_id_game(id)

    if(not game_old):
        raise HTTPException(404, "Nenhum jogo encontrado")
    
    if not gameDto.data_update: 
        data_update = datetime.now()
    else:
        data_update = gameDto.data_update 
        
    
    old_date = datetime.strptime(game_old["data_lancamento"], "%d-%m-%Y %H:%M:%S")

    game_new = Game(
        id= game_old["id"], 
        nome=  gameDto.nome if gameDto.nome else game_old["nome"], 
        data_lancamento= gameDto.data_lancamento if gameDto.data_lancamento else old_date, 
        data_update= data_update, 
    )

    return repository.save_game(game_new)

@app.delete("/game/{id}")
def delete_game(id: str):
    if (not repository.find_id_game(id)):
        raise HTTPException(404, "jogo não encontrado")
    repository.delete_game(id)

