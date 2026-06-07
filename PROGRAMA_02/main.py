class motocicleta:
    def __init__(self, marca, modelo, año):
        self.marca = marca
        self.moedlo = modelo
        self.año = año

    def mostrar_informacion(self):
        print(f"marca: {self.marca}")
        print(f"modelo: {self.modelo}")
        print(f"año: {self.año}")

        MI_MOTOCICLETA = motocicleta("Loncin", "LX250-15", 2025)
        MI_MOTOCICLETA.mostrar_informacion()
    