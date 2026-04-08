class Carro:  

    def __init__(self, marca, modelo, cor): 
        self.marca = marca    
        self.modelo = modelo  
        self.cor = cor


    def descrever(self): 
        return f"{self.marca} {self.modelo}, cor: {self.cor}"

meu_carro = Carro("Toyota", "corolla", "prata") 
carrinho = Carro("Trator", "bonito", "rosa com brilho")  

print(meu_carro.descrever())
print(meu_carro.marca)
print(carrinho.descrever())
print(carrinho.marca)