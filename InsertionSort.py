import time
import random
import sys


def insertion_sort(arr):
    lista = arr[:] 
    
    for i in range(1, len(lista)):
        chave = lista[i]
        j = i - 1
        while j >= 0 and chave < lista[j]:
            lista[j + 1] = lista[j]
            j -= 1
        lista[j + 1] = chave
    return lista

def medir_tempo(algoritmo, lista, nome_cenario):
    inicio = time.time()
    algoritmo(lista)
    fim = time.time()
    tempo_decorrido = fim - inicio
    print(f"[{nome_cenario}] Tempo: {tempo_decorrido:.6f} segundos")
    return tempo_decorrido

# --- Configuração dos Dados ---
TAMANHO = 20_000  

print(f"--- Testando INSERTION SORT com {TAMANHO} elementos ---\n")

# 1. Cenário Crescente (Melhor Caso)
dados_crescente = list(range(TAMANHO))
medir_tempo(insertion_sort, dados_crescente, "Crescente  ")

# 2. Cenário Aleatório (Caso Médio)
dados_aleatorio = list(range(TAMANHO))
random.shuffle(dados_aleatorio)
medir_tempo(insertion_sort, dados_aleatorio, "Aleatório  ")

# 3. Cenário Decrescente (Pior Caso)
dados_decrescente = list(range(TAMANHO, 0, -1))
medir_tempo(insertion_sort, dados_decrescente, "Decrescente")