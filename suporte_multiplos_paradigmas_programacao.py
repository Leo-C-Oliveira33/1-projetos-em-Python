# Programação procedural com Python
def fatorial(n):
    """Calcula o fatorial de um número n."""
    if n == 0:
        return 1
    else:
        return n * fatorial(n - 1)
print("Fatorial de 5 (procedural):", fatorial(5))    

    #programação orientada a objetos
class Fatorial:
    def calcular(self, n):
        """Calcula o fatorial de um número n."""
        if n == 0:
            return 1
        else:
            return n * self.calcular(n - 1)
f = Fatorial()
print("Fatorial de 5 (orientado a objeito):", f.calcular(5))  
# Exemplo de uso da classe Fatorial