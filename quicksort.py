import time
import random
import sys

sys.setrecursionlimit(10000)

def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    
    # Escolhe o elemento do meio como pivô 
    pivo = arr[len(arr) // 2]
    
    # Divide em três listas: menores, iguais e maiores que o pivô
    esquerda = [x for x in arr if x < pivo]
    meio = [x for x in arr if x == pivo]
    direita = [x for x in arr if x > pivo]
    
    # Chamada recursiva
    return quick_sort(esquerda) + meio + quick_sort(direita)

def medir(lista, nome):
    inicio = time.time()
    
    quick_sort(lista) 
    fim = time.time()
    return fim - inicio


TAMANHO = 100000

print(f"--- Resultados do Quick Sort ({TAMANHO} elementos) ---")

# 1. Crescente
l_cresc = list(range(TAMANHO))
t_cresc = medir(l_cresc, "Crescente")
print(f"Crescente:   {t_cresc:.5f} s")

# 2. Aleatório
l_aleat = list(range(TAMANHO))
random.shuffle(l_aleat)
t_aleat = medir(l_aleat, "Aleatório")
print(f"Aleatório:   {t_aleat:.5f} s")

# 3. Decrescente
l_decresc = list(range(TAMANHO, 0, -1))
t_decresc = medir(l_decresc, "Decrescente")
print(f"Decrescente: {t_decresc:.5f} s")