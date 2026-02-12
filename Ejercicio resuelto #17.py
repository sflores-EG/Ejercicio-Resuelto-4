#Ejercicio resuelto #17

import math

class circulo:
    def __init__(self, radio):
        self.radio = radio
        self.area_circulo = 0
        self.longitud_circulo = 0

    def area(self):
        self.area_circulo = math.pi * math.pow(self.radio, 2)
        return self.area_circulo
    
    def longitud(self):
        self.longitud_circulo = 2 * math.pi * self.radio
        return self.longitud_circulo
    
radio = int(input("Ingresa el radio del círculo: "))
calculo = circulo(radio)

print(f"El área del circulo es {calculo.area()}")
print(f"La longitud del círculo es {calculo.longitud()}")