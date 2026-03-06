import time
import random

def counting_sort_por_digito(arr, exp):
    n = len(arr)
    output = [0] * n
    count = [0] * 10 
    
    for i in range(n):
        index = arr[i] // exp
        count[index % 10] += 1
        
    for i in range(1, 10):
        count[i] += count[i - 1]
        
    i = n - 1
    while i >= 0:
        index = arr[i] // exp
        output[count[index % 10] - 1] = arr[i]
        count[index % 10] -= 1
        i -= 1
        
  
    for i in range(n):
        arr[i] = output[i]

def radix_sort(arr):
    if not arr: return arr
    lista = arr[:] # Cópia de segurança
    
    # Pega o maior número para saber quantos dígitos temos
    max_val = max(lista)
    
    # Aplica o counting sort para cada dígito (1, 10, 100...)
    exp = 1
    while max_val // exp > 0:
        counting_sort_por_digito(lista, exp)
        exp *= 10
            
    return lista

def medir(lista, nome):
    inicio = time.time()
    radix_sort(lista)
    fim = time.time()
    return fim - inicio


TAMANHO = 500000

print(f"--- Resultados do Radix Sort ({TAMANHO} elementos) ---")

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