from computador import Computador
class Professor:
    def __init__(self):
        self.PC=Computador()

    def iniciarAula(self):
        print('Professor irá fazer os preparativos e iniciar a aula')
        self.PC.conectar_projetor()
        self.PC.transmitir_aula()
        print('Professor Iniciou a aula')
    
    def encerrarAula(self):
        print('O Professor vai encerrar a Aula')
        self.PC.encerrar_aula()
        print('Professor Encerrou a aula')

prof=Professor()
prof.iniciarAula()
prof.encerrarAula()