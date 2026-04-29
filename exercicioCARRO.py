class Veiculo:
    def __init__(self, modelo: str, ano: int, preco: float):
        self.modelo = modelo
        self.ano = ano
        self.preco = preco

    def calcular_imposto(self) -> float:
        return self.preco * 0.10


class Carro(Veiculo):
    def __init__(self, modelo: str, ano: int, preco: float, marca: str):
        super().__init__(modelo, ano, preco)
        self.marca = marca

    def desconto(self) -> float:
        return self.preco * 0.05


class Moto(Veiculo):
    def __init__(self, modelo: str, ano: int, preco: float, cilindrada: int):
        super().__init__(modelo, ano, preco)
        self.cilindrada = cilindrada

    def calcular_imposto(self) -> float:
        return self.preco * 0.05


# Instâncias
carro = Carro(modelo="Civic", ano=2022, preco=120000.00, marca="Honda")
moto = Moto(modelo="CB 500", ano=2023, preco=35000.00, cilindrada=500)

# Resultados
print("=== CARRO ===")
print(f"Modelo : {carro.marca} {carro.modelo} ({carro.ano})")
print(f"Preço  : R$ {carro.preco:,.2f}")
print(f"Imposto: R$ {carro.calcular_imposto():,.2f}  (10%)")
print(f"Desconto: R$ {carro.desconto():,.2f}  (5%)")

print("\n=== MOTO ===")
print(f"Modelo    : {moto.modelo} ({moto.ano})")
print(f"Cilindrada: {moto.cilindrada} cc")
print(f"Preço     : R$ {moto.preco:,.2f}")
print(f"Imposto   : R$ {moto.calcular_imposto():,.2f}  (5%)")