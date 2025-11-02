height = 1.79
weight = 68.7
print(height)

bmi = weight / height ** 2


fam = ["liz", 1.73, "emma", 1.68, "mom", 1.71, "dad", 1.89]

print(fam)
print(fam[3:5])
print(fam[1:4])
print(fam[:4])
print(fam[5:])

fam[0:2] = ["lisa",1.74]
print(fam)
fam + ["me", 1.79]
print(fam)

del(fam[2])

fam.append(1.79)

x = ["a", "b", "c"]

y = list(x)
y = x[:]
y[1] = "z"

help(round)
help(compile)

#esto es una prueba
