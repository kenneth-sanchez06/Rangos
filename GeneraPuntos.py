# -*- coding: utf-8 -*-
import Punto as P
import random as rn
import matplotlib.pyplot as plt

def crear_lista (longitud):
    lista=[]
    for i in range(0,longitud):
        lista.append(P.Punto(rn.randint(1, 10), rn.randint(1, 10)))
    return lista
     
def ordena(lista):
    if len(lista) <= 1:
       return lista

    medio = len(lista) // 2
    izquierda = lista[:medio]
    derecha = lista[medio:]

    izquierda_ordenada = ordena(izquierda)
    derecha_ordenada = ordena(derecha)
    return mezclar(izquierda_ordenada, derecha_ordenada)

def mezclar(izquierda, derecha):
    resultado = []
    i = j = 0
    while i < len(izquierda) and j < len(derecha):
        if izquierda[i].x <= derecha[j].x:
            resultado.append(izquierda[i])
            i += 1
        else:
            resultado.append(derecha[j])
            j += 1
    resultado.extend(izquierda[i:])
    resultado.extend(derecha[j:])
    return resultado

def divide_sectores(lista):
    if len(lista) <= 1:
        return lista
    
    medio = len(lista) // 2
    izquierda = lista[:medio]
    derecha = lista[medio:]
    
    proc_izquierda=divide_sectores(izquierda)
    proc_derecha=divide_sectores(derecha)
    lista_completa =dominio_total(proc_izquierda, proc_derecha)
    return lista_completa

def dominio_total(izquierda, derecha):
    for i in range(len(izquierda)):
        for j in range(len(derecha)):
            if izquierda[i].y <= derecha[j].y and izquierda[i].x <= derecha[j].x:
                if not (izquierda[i].y == derecha[j].y and izquierda[i].x == derecha[j].x):
                    derecha[j].contador += 1
    resultado = izquierda + derecha
    return resultado

def graficar(lista_puntos):
    for p in lista_puntos:
        plt.scatter(p.x, p.y, color="blue")
        plt.text(p.x + 0.2, p.y, f"{p.contador}", fontsize=10, va="center")
    plt.xlabel("X")
    plt.ylabel("Y")
    plt.grid(True)
    plt.xlim(0, 11)
    plt.ylim(0, 11)
    plt.show()

lista = crear_lista(6)
print("Lista original")
print(lista)
lista_ordenada = ordena(lista)
print("Lista ordenada")
print(lista_ordenada)
lista_dominio= divide_sectores(lista_ordenada)
print("Lista con dominios")
print(lista_dominio)

graficar(lista_dominio)