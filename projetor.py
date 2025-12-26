class Projetor:
    def __init__(self, estaLigado=False, estaTransmitindo=False):
        self.estaLigado = estaLigado
        self.estaTransmitindo = estaTransmitindo



    def ligar_desligar(self):
        if(self.estaLigado is False):
            print(20 * '=')
            print('\nLigando o Projetor\n')
            print(20 * '=')
            self.estaLigado = True
        else:
            print(20 * '=')
            print('\nDesligando o Projetor\n')
            print(20 * '=')
            self.estaLigado = False
    
    def transmitir_aula(self):
        if(self.estaTransmitindo is False):
            print(20 * '=')
            print('\nIniciando Transmissão da Aula\n')
            self.estaTransmitindo = True
        else:
            print(20 * '=')
            print('\nTerminando Transmissão da Aula\n')
            self.estaTransmitindo = False

#projetor1 = Projetor()
#projetor1.ligar_desligar()
#projetor1.transmitir_aula()
#projetor1.transmitir_aula()
#projetor1.ligar_desligar()