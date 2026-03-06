class VidaFeliz:
    def __init__(self, nome, saude, felicidade):
        self.nome = nome
        self.saude = saude
        self.felicidade = felicidade

    def fazer_exercicio(self):
        self.saude += 2
        self.felicidade += 1
        print(f"{self.nome} fez exercicio e se sente melhor ! saude: {self.saude} | felicidade: {self.felicidade}")

    def dormir(self):
        self.felicidade += 2
        print(f"{self.nome} descansou e relaxou. Felicade agora: {self.felicidade}")

    def mostrar_status(self):
        print(f"Pessoa {self.nome} | saude: {self.saude} | felicidade: {self.felicidade}")

vida1 = VidaFeliz("julia", 7, 6)
vida2 = VidaFeliz("ana", 8, 7)
vida3 = VidaFeliz("nana", 5, 4)

vida1.mostrar_status()
vida1.fazer_exercicio()

print()

vida2.mostrar_status()
vida2.dormir()

print()

vida3.mostrar_status()
vida3.fazer_exercicio()

print()


