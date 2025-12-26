from projetor import Projetor
class Computador:
    def __init__(self, estaConectado=False):
        self.projetor = Projetor()
        self.estaConectado = estaConectado

    def conectar_projetor(self):
        if self.projetor.estaLigado is True:
            print(20* '*')
            print("Projetor já está ligado\nConectar Projetor")
            self.estaConectado=True
            print('Projetor Conectado, pronto para transmitir a aula')
        else:
            print(20* '*')
            print('Ligando Projetor')
            self.projetor.ligar_desligar()
            print('Conectar Projetor')
            self.estaConectado=True
            print('Projetor Conectado, pronto para transmitir a aula')
    
    def transmitir_aula(self):
        if self.projetor.estaLigado is True and self.estaConectado is True:
            self.projetor.transmitir_aula()
        else:
            print('Projetor não conectado ou não ligado. Ligar e conectar:')
            self.conectar_projetor()
            self.projetor.transmitir_aula()

    def encerrar_aula(self):
        print(20* '*')
        if self.projetor.estaLigado is True and self.estaConectado is True:
# se as variaveis de transmissao e atividade do projetor forem verdadeiras, no segundo uso do metodo, ele irá desligar/encerrar transmissão.
            self.projetor.transmitir_aula()
            self.estaConectado=False
            print('Projetor Desconectado')
            self.projetor.ligar_desligar()
        else:
            print('Não há transmissões a serem encerradas\n')


#PC = Computador()
#PC.conectar_projetor()
#PC.transmitir_aula()
#PC.encerrar_aula()