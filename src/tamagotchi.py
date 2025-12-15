class Tamagotchi:

    def __init__(self, energiaMax:int, saciedadeMax:int, limpezaMax:int, idadeMax:int ):
        self.energiaMax = energiaMax
        self.saciedadeMax = saciedadeMax
        self.limpezaMax = limpezaMax
        self.idadeMax = idadeMax
        self.energiaAtual = energiaMax
        self.saciedadeAtual = saciedadeMax
        self.limpezaAtual = limpezaMax
        self.idadeAtual = 0
        self.diamantes = 0
        self.estaVivo = True

    def getEnergiaMax(self):
        return self.energiaMax

    def getSaciedadeMax(self):
        return self.saciedadeMax

    def getLimpezaMax(self):
        return self.limpezaMax

    def getIdadeMax(self):
        return self.idadeMax

    def getEnergiaAtual(self):
        return self.energiaAtual

    def getSaciedadeAtual(self):
        return self.saciedadeAtual

    def getLimpezaAtual(self):
        return self.limpezaAtual

    def getIdadeAtual(self):
        return self.idadeAtual

    def getDiamantes(self):
        return self.diamantes

    def getEstaVivo(self):
        return self.estaVivo

    def brincar(self):
        if not self.estaVivo:
            return False

        self.energiaAtual -= 2
        self.saciedadeAtual -= 1
        self.limpezaAtual -= 3
        self.diamantes += 1
        self.idadeAtual += 1

        if self.energiaAtual <= 0:
            self.energiaAtual = 0
            self.estaVivo = False
            return self.estaVivo

        if self.saciedadeAtual <= 0:
            self.saciedadeAtual = 0
            self.estaVivo = False
            return self.estaVivo

        if self.limpezaAtual <= 0:
            self.limpezaAtual = 0
            self.estaVivo = False
            return self.estaVivo

        if self.idadeAtual > self.idadeMax:
            self.idadeAtual = self.idadeMax
            self.estaVivo = False
            return self.estaVivo

        return self.estaVivo

    def comer(self):
        if not self.estaVivo:
            return False

        self.energiaAtual -= 1
        self.saciedadeAtual += 4
        self.limpezaAtual -= 2
        self.idadeAtual += 1

        if self.energiaAtual <= 0:
            self.energiaAtual = 0
            self.estaVivo = False
            return self.estaVivo

        if self.saciedadeAtual <= 0:
            self.saciedadeAtual = 0
            self.estaVivo = False
            return self.estaVivo

        if self.limpezaAtual <= 0:
            self.limpezaAtual = 0
            self.estaVivo = False
            return self.estaVivo

        if self.idadeAtual > self.idadeMax:
            self.idadeAtual = self.idadeMax
            self.estaVivo = False
            return self.estaVivo

        return self.estaVivo

    def dormir(self):
        if not self.estaVivo:
            return False

        turno = self.energiaMax - self.energiaAtual
        if turno < 5:
            return False

        self.energiaAtual = self.energiaMax
        self.saciedadeAtual -= 2
        self.idadeAtual += turno

        if self.energiaAtual <= 0:
            self.energiaAtual = 0
            self.estaVivo = False
            return self.estaVivo

        if self.saciedadeAtual <= 0:
            self.saciedadeAtual = 0
            self.estaVivo = False
            return self.estaVivo

        if self.limpezaAtual <= 0:
            self.limpezaAtual = 0
            self.estaVivo = False
            return self.estaVivo

        if self.idadeAtual > self.idadeMax:
            self.idadeAtual = self.idadeMax
            self.estaVivo = False
            return self.estaVivo

        return self.estaVivo

    def banhar(self):
        if not self.estaVivo:
            return False

        self.energiaAtual -= 3
        self.saciedadeAtual -= 1
        self.limpezaAtual = self.limpezaMax
        self.idadeAtual += 2

        if self.energiaAtual <= 0:
            self.energiaAtual = 0
            self.estaVivo = False
            return self.estaVivo

        if self.saciedadeAtual <= 0:
            self.saciedadeAtual = 0
            self.estaVivo = False
            return self.estaVivo

        if self.limpezaAtual <= 0:
            self.limpezaAtual = 0
            self.estaVivo = False
            return self.estaVivo

        if self.idadeAtual > self.idadeMax:
            self.idadeAtual = self.idadeMax
            self.estaVivo = False
            return self.estaVivo

        return self.estaVivo