import time
import random
import sys

def bubble_sort(arr):
   
    lista = arr[:] 
    n = len(lista)
    
    for i in range(n):
        trocou = False
        
        # O laço interno vai até n-i-1 porque os últimos 'i' elementos 
        # já estão garantidamente em suas posições finais 
        for j in range(0, n - i - 1):
            if lista[j] > lista[j + 1]:
                # Realiza a troca 
                lista[j], lista[j + 1] = lista[j + 1], lista[j]
                trocou = True
        
        # Se não houve troca nesta passagem, a lista já está ordenada
        if not trocou:
            break
            
    return lista

def medir_tempo(algoritmo, lista, nome_cenario):
    inicio = time.time()
    algoritmo(lista)
    fim = time.time()
    tempo_decorrido = fim - inicio
    print(f"[{nome_cenario}] Tempo: {tempo_decorrido:.6f} segundos")
    return tempo_decorrido


TAMANHO = 20_000

print(f"--- Testando BUBBLE SORT com {TAMANHO} elementos ---\n")

# 1. Cenário Crescente (Melhor Caso)
dados_crescente = list(range(TAMANHO))
medir_tempo(bubble_sort, dados_crescente, "Crescente  ")

# 2. Cenário Aleatório (Caso Médio)
dados_aleatorio = list(range(TAMANHO))
random.shuffle(dados_aleatorio)
medir_tempo(bubble_sort, dados_aleatorio, "Aleatório  ")

# 3. Cenário Decrescente (Pior Caso)
dados_decrescente = list(range(TAMANHO, 0, -1))
medir_tempo(bubble_sort, dados_decrescente, "Decrescente")