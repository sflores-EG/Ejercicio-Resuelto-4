#Ejercicio resuelto #12

class nomina:
    def __init__(self, horas_trabajadas, valor_hora, tasa_retencion):
        self.horas_trabajadas = horas_trabajadas
        self.valor_horas = valor_hora
        self.tasa_retencion = tasa_retencion

        self.salario_neto = 0
        self.salario_bruto = 0
        self.valor_retencion = 0

    def bruto(self):
        self.salario_bruto = self.horas_trabajadas * self.valor_horas
        return self.salario_bruto
    
    def retencion(self):
        self.valor_retencion = self.salario_bruto * (self.tasa_retencion/100)
        return self.valor_retencion
    
    def neto(self):
        self.salario_neto = self.salario_bruto - self.valor_retencion
        return self.salario_neto
    
valores = nomina(48, 5000, 12.5)

print(f"el salario bruto es {valores.bruto()}")
print(f"el valor de retencion es {valores.retencion()}")
print(f"el salario neto es {valores.neto()}")