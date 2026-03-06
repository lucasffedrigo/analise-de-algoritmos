import time
import random

def shell_sort(arr):
    lista = arr[:] 
    n = len(lista)
    gap = n // 2 # Começa dividindo a lista ao meio
    
    while gap > 0:
        
        for i in range(gap, n):
            temp = lista[i]
            j = i
            # Move os elementos do gap que são maiores que o temp
            while j >= gap and lista[j - gap] > temp:
                lista[j] = lista[j - gap]
                j -= gap
            lista[j] = temp
        
        # Reduz o gap pela metade
        gap //= 2
            
    return lista

def medir(lista, nome):
    inicio = time.time()
    shell_sort(lista)
    fim = time.time()
    return fim - inicio


TAMANHO = 5000

print(f"--- Resultados do Shell Sort ({TAMANHO} elementos) ---")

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