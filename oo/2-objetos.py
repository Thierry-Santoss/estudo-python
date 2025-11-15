class Game:
    nome = ""
    yearLaunch = 0
    multiplayer = False
    note = 0


# Primeiro jogo
game1 = Game()
game1.nome = "The Legend of Zelda"
game1.yearLaunch = 2017
game1.multiplayer = False
game1.note = 9.5

# Primeiro jogo
game2 = Game()
game2.nome = "Fortnite"
game2.yearLaunch = 2017
game2.multiplayer = True
game2.note = 8.5

print("Dados do Jogo")
print(f"\nNome do jogo: {game1.nome}\nAno de Lançamento: {game1.yearLaunch}")
print(f"\nNome do jogo: {game2.nome}\nAno de Lançamento: {game2.yearLaunch}")
