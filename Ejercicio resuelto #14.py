#Ejercicio resuelto #14
import math

class potencias:
    def __init__(self, valor_ingresado):
        self.valor_ingresado = valor_ingresado
        self.valor_cuadrado = 0
        self.valor_cubo = 0

    def cuadrado(self):
        self.valor_cuadrado = math.pow(self.valor_ingresado, 2)
        return self.valor_cuadrado
    
    def cubo(self):
        self.valor_cubo = math.pow(self.valor_ingresado, 3)
        return self.valor_cubo
   
numero = int(input("ingresa un número: "))  
valor = potencias(numero)

print(f"el valor de {numero} al cuadrado es {valor.cuadrado()}")
print(f"el valor de {numero} al cubo es {valor.cubo()}")