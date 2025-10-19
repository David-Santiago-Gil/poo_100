# Solución ejercicio 17: Encapsulamiento con atributos "privados" y métodos privados
class Banco:
    def __init__(self): self.__saldo = 0
    def depositar(self,c): self.__saldo += c
    def _estado_interno(self): return self.__saldo  # convención protegido

if __name__ == '__main__':
    b = Banco(); b.depositar(100); print(b._estado_interno())
