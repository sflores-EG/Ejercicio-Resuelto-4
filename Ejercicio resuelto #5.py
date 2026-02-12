#Ejercicio resuelto #5
import math

class calculo:
    def __init__(self, x_inicial, y_inicial):
        self.suma = 0 
        self.x = x_inicial 
        self.y = y_inicial

    def suma_de_valores(self):
        self.suma = self.suma + self.x
        return self.suma
    
    def valor_x(self):
        self.x = self.x + math.pow(self.y, 2)
        return self.x
    
    def resultado(self):
        return self.suma + (self.x/self.y)
    
calcular = calculo(20, 40) 

calcular.suma_de_valores()
calcular.valor_x()

print(f"la suma es {calcular.resultado()}")