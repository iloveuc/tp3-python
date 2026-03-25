from tp3exo1 import *

def arbreCouvrant(n,Aretes):
	A = {i:[] for i in range(n)}
	C = [i for i in range(n)]
	m = n
	#for i in range(len(Aretes)):
	#	for j in range(len(Aretes)):
	#		if(Aretes[i][2]<Aretes[j][2]):
	#			Aretes[i],Aretes[j] = Aretes[j],Aretes[i]
	#print(Aretes)
	Aretes.sort(key=lambda t:t[2])
	while(m > 1):
		for i in Aretes:
			u, v = i[0], i[1]
			if C[u] != C[v]:
				A[u].append(v)
				A[v].append(u)
			Cv = C[v]
			for s in range(len(C)):
				if(C[s]==Cv): C[s]=C[u]
			m -= 1
	return A;

A = aretes([(6,20),(67,18),(96,4),(32,45)])
#print(A)
print(arbreCouvrant(4, A))

p = pointsAleatoire(20,10,20)
a = arbreCouvrant(20,aretes(p))
#dessinGraphe(p,a)

def parcoursArbre(n, Adj):
	P = [0]
	C = []
	while(len(P) != 0):
		s = P.pop()
		if s not in C:
			C.append(s)
		for v in Adj[s]:
			if v not in C:
				P.append(v)
	#print(C)
	return C

def VdC(points):
	n = len(points)
	a = aretes(points)
	#print(a)
	p = parcoursArbre(n,arbreCouvrant(n,a))
	total = 0
	for i in range(len(p)-1):
		for j in a:
			if (j[0] == p[i] and j[1] == p[i+1]) or (j[1] == p[i] and j[0] == p[i+1]):
				total += j[2]
	for j in a:
		if (j[0] == p[0] and j[1] == p[-1]) or (j[1] == p[-1] and j[0] == p[0]):
			total += j[2]
	return (p,total)

p = [(6,60),(67,62),(96,76),(32,35),(70,39),(98,24),(129,30),(121,3),(48,10),(12,8)]
print(VdC(p))
dessinParcours(p,parcoursArbre(len(p),arbreCouvrant(10,aretes(p))))

#p = pointsAleatoire(150,100,200) #150 points >  10s
#print(VdC(p))
#dessinParcours(p,parcoursArbre(len(p),arbreCouvrant(len(p),aretes(p))))