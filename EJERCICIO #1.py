#Primrer Ejercicio
class Libro:
    def __init__(self, n, a, an):
        self.n = n
        self.a = a
        self.an = an
    def ver(self):
        print(self.n, "-", self.a, "-", self.an)

class Biblioteca:
    def __init__(self, nom):
        self.nom = nom
        self.lista = []
    def agregar(self, x):
        self.lista.append(x)
    def existeLibro(self, nombre):
        encontrado = 0
        for i in range(len(self.lista)):
            if self.lista[i].n == nombre:
                print("Encontrado en", self.nom)
                self.lista[i].ver()
                encontrado = 1
        if encontrado == 0:
            print("No esta en", self.nom)
    def contar(self):
        c = 0
        for i in range(len(self.lista)):
            c = c + 1
        return c
    def mostrar(self):
        print("Biblioteca:", self.nom)
        for i in range(len(self.lista)):
            self.lista[i].ver()

b1 = Biblioteca("Norte")
b2 = Biblioteca("Sur")
l1 = Libro("Python", "Luz", 2020)
l2 = Libro("Java", "Ana", 2019)
l3 = Libro("C++", "Camila", 2018)
l4 = Libro("Redes", "Juanita", 2021)
b1.agregar(l1)
b1.agregar(l2)
b2.agregar(l3)
b2.agregar(l4)
b1.mostrar()
b2.mostrar()
print("Busqueda:")
b1.existeLibro("Python")
print("Mayor cantidad:")
if b1.contar() > b2.contar():
    print(b1.nom)
elif b2.contar() > b1.contar():
    print(b2.nom)
else:
    print("Empate:", b1.nom, "y", b2.nom)




























    
