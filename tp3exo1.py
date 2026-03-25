from dessins import *
from math import *
from random import *

def distance(A,B):
	xA = A[0]
	yA = A[1]
	xB = B[0]
	yB = B[1]
	return sqrt((xB-xA)**2 + (yB-yA)**2)

A, B, C = (121,77), (48,70), (12,72)
#print(distance(A,B), distance(A,C), distance(B,C))

def aretes(P):
	L = []
	for i in range(len(P)):
		for j in range(len(P)):
			if i != j:
				if (j,i,distance(P[i],P[j])) not in L:
					L.append((i,j,distance(P[i],P[j])))
	return L
	# [(i,j,distance(P[i],P[j])) for i in range (len(P)) for j in range(i+1nlen(Points))]

P = [(6,20),(67,18),(96,4),(32,45)]
#print(aretes(P))

def pointsAleatoire(n, xmax,ymax):
	L = []
	for i in range(n):
		x = xmax * random()
		y = ymax * random()
		L.append((x,y))
	return L
	# [random()*xmax,random()*ymax for _ in range (n)]

L = pointsAleatoire(500,10,20)
#print(L)
#dessinPoints(L)

def listesAdjacence(n,A):
	d = {}
	for i in range(n):
		L = []
		for j in A:
			if j[0] == i:
				L.append(j[1])
			if j[1] == i:
				L.append(j[0])
		d[i] = L
	return(d)

A = [(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]
#print(listesAdjacence(4, A))
#dessinGraphe(A,listesAdjacence(4, A))

#autre dico
#def listeAdjacence(n,A):
#	Adj = {i:[] for i in range(n)}
#	for i,j in A:
#		Adj[i].append(j)
#		Adj[j].append(i)
#	return Adj