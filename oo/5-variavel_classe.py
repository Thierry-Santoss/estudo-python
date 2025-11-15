class Game:
    total_games = 0 # Variável de classe para contar o número total de jogos
    def __init__(self, name="", yearLaunch=0, multiplayer=False, note=0):
        self.name = name
        self.yearLaunch = yearLaunch
        self.multiplayer = multiplayer
        self.note = note
        self.totalEvaluation = note
        self.evaluators = 1
        Game.total_games += 1

    def __str__(self):
        return f"Game: {self.name}"

    def techical_sheet(self):
        print("Dados do Jogo")
        print(f"Nome do jogo: {self.name}")
        print(f"Ano de Lançamento: {self.yearLaunch}")
        print(f"Modo multiplayer: {self.multiplayer}")
        print(f"Avaliação do Jogo: {self.note}\n")

    def evaluete(self, note):
        self.totalEvaluation += note
        self.evaluators += 1

    def average(self):
        print(f"Média do jogo {self.name}: {self.totalEvaluation / self.evaluators:.2f}")


game1 = Game("The Legende of Zelda", 2014, False, 9.5)
game2 = Game("Fortnite", 2017, True, 8.0)

game1.techical_sheet()
game2.techical_sheet()

game1.evaluete(9.0)
game1.evaluete(7.5)
game1.average()

game2.evaluete(5.0)
game2.evaluete(1.5)
game2.average()

# Exibindo o número total de jogos criados 
print(f"Total de jogos criados: {Game.total_games}")