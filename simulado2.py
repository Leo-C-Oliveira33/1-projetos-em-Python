"""
def foo(n):
    if n > 1:
        return n * foo(n - 1)
    return n

print(foo(4)) 
"""
class Carro (object):
    def FaleComigo (self):
        print("Sou um carro")

class Fusca (Carro):
    def FaleComUmFusca (self):
        print("Sou um fusca")

x = Carro()
y = Fusca()

x.FaleComigo()
y.FaleComigo()