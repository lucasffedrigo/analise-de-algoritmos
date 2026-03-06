import time
import random

def heapify(arr, n, i):
    maior = i  # Inicializa o maior como a raiz
    esquerda = 2 * i + 1
    direita = 2 * i + 2
    
    # Vê se o filho da esquerda existe e é maior que a raiz
    if esquerda < n and arr[esquerda] > arr[maior]:
        maior = esquerda
        
    # Vê se o filho da direita existe e é maior que o maior até agora
    if direita < n and arr[direita] > arr[maior]:
        maior = direita
        
    # Se o maior não é a raiz
    if maior != i:
        arr[i], arr[maior] = arr[maior], arr[i]  # Troca
        heapify(arr, n, maior)  # Heapify recursivamente a sub-árvore afetada

def heap_sort(arr):
    lista = arr[:] # Cópia de segurança
    n = len(lista)
    
    # Constrói o Max-Heap
    for i in range(n // 2 - 1, -1, -1):
        heapify(lista, n, i)
        
    # Extrai os elementos um a um
    for i in range(n - 1, 0, -1):
        lista[i], lista[0] = lista[0], lista[i]  # Move o atual raiz para o fim
        heapify(lista, i, 0)  # Chama max heapify na heap reduzida
        
    return lista

def medir(lista, nome):
    inicio = time.time()
    heap_sort(lista)
    fim = time.time()
    return fim - inicio

TAMANHO = 100000

print(f"--- Resultados do Heap Sort ({TAMANHO} elementos) ---")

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