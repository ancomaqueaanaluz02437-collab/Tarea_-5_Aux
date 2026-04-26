#Segundo Ejercicio
class Animal:
    def __init__(self, n, e, d):
        self.n = n
        self.e = e
        self.d = d
        
class Perro(Animal):
    def __init__(self, n, e, d, b, l):
        Animal.__init__(self, n, e, d)
        self.b = b
        self.l = l
        
class Gato(Animal):
    def __init__(self, n, e, d, c, le):
        Animal.__init__(self, n, e, d)
        self.c = c
        self.le = le

class Centro:
    def __init__(self, nom):
        self.nom = nom
        self.lp = []
        self.lg = []
    def addPerro(self, p):
        self.lp.append(p)
    def addGato(self, g):
        self.lg.append(g)
    def ordenarPerros(self):
        for i in range(len(self.lp)):
            for j in range(len(self.lp)-1):
                a = self.lp[j]
                b = self.lp[j+1]
                if (a.e > b.e) or (a.e == b.e and a.d > b.d) or (a.e == b.e and a.d == b.d and a.n > b.n):
                    self.lp[j], self.lp[j+1] = self.lp[j+1], self.lp[j]
    def ordenarGatos(self):
        for i in range(len(self.lg)):
            for j in range(len(self.lg)-1):
                a = self.lg[j]
                b = self.lg[j+1]
                if (a.le < b.le) or (a.le == b.le and a.e < b.e) or (a.le == b.le and a.e == b.e and a.n > b.n):
                    self.lg[j], self.lg[j+1] = self.lg[j+1], self.lg[j]
    def verificar(self):
        todos = self.lp + self.lg
        for i in range(len(todos)):
            cont = 0
            for j in range(len(todos)):
                if todos[i].d == todos[j].d:
                    cont = cont + 1
            if cont > 1:
                print("Dueño:", todos[i].d, "->", cont, "animales")
                return

c = Centro("Vet Central")
p1 = Perro("Rocky", 3, "Lucia", True, True)
p2 = Perro("Max", 2, "Ana", False, True)
g1 = Gato("Michi", 4, "Lucia", True, True)
g2 = Gato("Luna", 1, "Catherine", False, False)
c.addPerro(p1)
c.addPerro(p2)
c.addGato(g1)
c.addGato(g2)
c.ordenarPerros()
c.ordenarGatos()
print("\nPerros:")
for i in range(len(c.lp)):
    print(c.lp[i].n, c.lp[i].e, c.lp[i].d)
print("\nGatos:")
for i in range(len(c.lg)):
    print(c.lg[i].n, c.lg[i].e, c.lg[i].d)
print("\nVerificacion:")
c.verificar()






























