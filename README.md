# 📊 Análise de Algoritmos de Ordenação

![Linguagem](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Status](https://img.shields.io/badge/Status-Concluído-success?style=for-the-badge)

## 📌 Sobre o Projeto
[cite_start]Este repositório contém o trabalho prático da disciplina de Análise de algoritmo e Análise em grafos [cite: 3][cite_start], desenvolvido para o Departamento de Informática da Universidade Estadual de Maringá (UEM). 

[cite_start]O projeto consiste na implementação e na análise comparativa de desempenho de oito diferentes algoritmos de ordenação[cite: 10]. Os testes avaliaram o tempo de execução para diferentes volumes de dados organizados de forma crescente, decrescente e aleatória.

## ⚙️ Algoritmos Implementados
1. [cite_start]**Insertion Sort:** Particiona o vetor em uma região ordenada e outra não ordenada, realizando deslocamentos sucessivos até encontrar a posição correta de inserção[cite: 13, 14].
2. [cite_start]**Bubble Sort:** Percorre a lista comparando pares vizinhos e realizando trocas, empurrando os maiores valores para o final da sequência a cada iteração[cite: 32, 33].
3. [cite_start]**Seleção Direta:** Busca iterativamente o menor elemento da seção não ordenada e o troca com a primeira posição disponível[cite: 51].
4. [cite_start]**Shell Sort:** Quebra a lista em sub-listas baseadas em um intervalo, permitindo trocas de elementos que estão distantes uns dos outros[cite: 70].
5. [cite_start]**Quick Sort:** Utiliza a lógica de particionamento escolhendo um pivô, separando os menores à esquerda e maiores à direita, de forma recursiva[cite: 82, 83, 84].
6. [cite_start]**Heap Sort:** Simula uma árvore binária completa (Max-Heap), extraindo sempre o maior elemento do topo e reorganizando a árvore[cite: 104, 105].
7. [cite_start]**Merge Sort:** Divide a lista recursivamente ao meio até isolar os elementos, realizando em seguida a junção (merge) de forma ordenada[cite: 128, 129].
8. [cite_start]**Radix Sort:** Ordena processando os dígitos individualmente (das unidades para as mais significativas) em "caixas", sem realizar comparações diretas entre os números[cite: 149, 150].

## 📈 Resumo da Análise e Conclusões
Com base nos testes realizados, foi possível concluir que:

* [cite_start]**Algoritmos Básicos:** O **Insertion Sort** e o **Bubble Sort** possuem um desempenho excelente em seu melhor caso (dados crescentes)[cite: 22, 41]. [cite_start]No entanto, em listas decrescentes ou com dados aleatórios em grande volume, o tempo de execução aumenta drasticamente, mostrando que não escalam bem[cite: 23, 24, 42].
* [cite_start]**Comportamento Uniforme:** A **Seleção Direta** [cite: 61][cite_start], o **Heap Sort** [cite: 125] [cite_start]e o **Merge Sort** [cite: 147] apresentaram tempos de execução praticamente idênticos para os três cenários (crescente, decrescente e aleatório). [cite_start]O Heap Sort, em especial, mostrou-se muito estável e previsível, sem sofrer com "piores casos"[cite: 126].
* [cite_start]**Alta Eficiência:** O **Shell Sort** trouxe uma queda drástica no tempo de execução em relação aos algoritmos mais simples[cite: 79]. [cite_start]Já o **Quick Sort** demonstrou um desempenho excepcional, resolvendo grandes volumes de dados em frações minúsculas de segundo[cite: 101, 102].
* [cite_start]**Destaque Numérico:** O **Radix Sort** provou ser incrivelmente rápido para a ordenação de inteiros, chegando a superar o Quick Sort e o Merge Sort em cenários numéricos específicos, pois sua complexidade depende apenas da quantidade de dígitos, ignorando a ordem inicial dos dados[cite: 169, 170].

> 📄 **Nota:** A documentação completa com todos os tempos de execução registrados encontra-se no arquivo PDF em anexo neste repositório.

## 🚀 Como Executar
1. Clone este repositório:
   ```bash
   git clone https://github.com/lucasffedrigo/analise-de-algoritmos
