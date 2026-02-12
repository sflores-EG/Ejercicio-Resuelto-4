#Ejercicio resuelto #5

class edades:
    def __init__(self, juan_edad):
        self.juan_edad = juan_edad
        self.alberto_edad = 0
        self.ana_edad = 0

    def calcular_edad_alberto(self):
        self.alberto_edad = self.juan_edad * 2/3
        return self.alberto_edad
    
    def calcular_edad_ana(self):
        self.ana_edad = self.juan_edad * 4/3
        return self.ana_edad
    
    def calcular_edad_madre(self):
        return self.juan_edad + self.alberto_edad + self.ana_edad

juan_edad = 9
calcular = edades(juan_edad)

print(f"la edad de alberto es {calcular.calcular_edad_alberto()}")
print(f"la edad de ana es {calcular.calcular_edad_ana()}")
print(f"la edad de la madre es {calcular.calcular_edad_madre()}")