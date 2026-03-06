import time
import random

def selection_sort(arr):
    lista = arr[:] 
    n = len(lista)
    
    for i in range(n):
        min_idx = i
        
        # Busca o menor elemento no restante da lista
        for j in range(i + 1, n):
            if lista[j] < lista[min_idx]:
                min_idx = j
                
        # Troca o menor elemento encontrado com a posição atual
        lista[i], lista[min_idx] = lista[min_idx], lista[i]
            
    return lista

def medir(lista, nome):
    inicio = time.time()
    selection_sort(lista)
    fim = time.time()
    return fim - inicio


TAMANHO = 10000

print(f"--- Resultados da Seleção Direta ({TAMANHO} elementos) ---")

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