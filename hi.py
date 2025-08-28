import random
import numpy as np

def cumprimento(texto):
    print(f"Olá,{texto}!")

def sorteio_7_numeros():
    numeros = random.sample(range(1, 100), 7)
    print(f"""Números sorteados: {numeros}
            Média: {np.mean(numeros):.2f}""")


cumprimento("Gustavo de Oliveira da Silva")
sorteio_7_numeros()

