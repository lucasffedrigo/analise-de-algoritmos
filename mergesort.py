import time
import random

def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    
    # 1. Divisão (Divide ao meio)
    meio = len(arr) // 2
    esquerda = arr[:meio]
    direita = arr[meio:]
    
    # 2. Conquista (Recursão)
    esquerda = merge_sort(esquerda)
    direita = merge_sort(direita)
    
    # 3. Combinação (Merge)
    return merge(esquerda, direita)

def merge(esquerda, direita):
    resultado = []
    i = j = 0
    
    # Compara e junta as duas metades ordenadas
    while i < len(esquerda) and j < len(direita):
        if esquerda[i] < direita[j]:
            resultado.append(esquerda[i])
            i += 1
        else:
            resultado.append(direita[j])
            j += 1
            
    # Adiciona o que sobrou (se houver)
    resultado.extend(esquerda[i:])
    resultado.extend(direita[j:])
    
    return resultado

def medir(lista, nome):
    inicio = time.time()
    merge_sort(lista)
    fim = time.time()
    return fim - inicio

TAMANHO = 100000

print(f"--- Resultados do Merge Sort ({TAMANHO} elementos) ---")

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