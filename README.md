# 📊 Análise de Algoritmos de Ordenação

![Linguagem](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Status](https://img.shields.io/badge/Status-Concluído-success?style=for-the-badge)

## 📌 Sobre o Projeto
Este repositório contém o trabalho prático da disciplina de Análise de algoritmo e Análise em grafos, desenvolvido para o Departamento de Informática da Universidade Estadual de Maringá (UEM). 

O projeto consiste na implementação e na análise comparativa de desempenho de oito diferentes algoritmos de ordenação. Os testes avaliaram o tempo de execução para diferentes volumes de dados organizados de forma crescente, decrescente e aleatória.

## ⚙️ Algoritmos Implementados
1. **Insertion Sort:** Particiona o vetor em uma região ordenada e outra não ordenada, realizando deslocamentos sucessivos até encontrar a posição correta de inserção.
2. **Bubble Sort:** Percorre a lista comparando pares vizinhos e realizando trocas, empurrando os maiores valores para o final da sequência a cada iteração.
3. **Seleção Direta:** Busca iterativamente o menor elemento da seção não ordenada e o troca com a primeira posição disponível.
4. **Shell Sort:** Quebra a lista em sub-listas baseadas em um intervalo, permitindo trocas de elementos que estão distantes uns dos outros.
5. **Quick Sort:** Utiliza a lógica de particionamento escolhendo um pivô, separando os menores à esquerda e maiores à direita, de forma recursiva.
6. **Heap Sort:** Simula uma árvore binária completa (Max-Heap), extraindo sempre o maior elemento do topo e reorganizando a árvore.
7. **Merge Sort:** Divide a lista recursivamente ao meio até isolar os elementos, realizando em seguida a junção (merge) de forma ordenada.
8. **Radix Sort:** Ordena processando os dígitos individualmente (das unidades para as mais significativas) em "caixas", sem realizar comparações diretas entre os números.

## 📈 Resumo da Análise e Conclusões
Com base nos testes realizados, foi possível concluir que:

* **Algoritmos Básicos:** O **Insertion Sort** e o **Bubble Sort** possuem um desempenho excelente em seu melhor caso (dados crescentes). No entanto, em listas decrescentes ou com dados aleatórios em grande volume, o tempo de execução aumenta drasticamente, mostrando que não escalam bem.
* **Comportamento Uniforme:** A **Seleção Direta** , o **Heap Sort** e o **Merge Sort** apresentaram tempos de execução praticamente idênticos para os três cenários (crescente, decrescente e aleatório). O Heap Sort, em especial, mostrou-se muito estável e previsível, sem sofrer com "piores casos".
* **Alta Eficiência:** O **Shell Sort** trouxe uma queda drástica no tempo de execução em relação aos algoritmos mais simples. Já o **Quick Sort** demonstrou um desempenho excepcional, resolvendo grandes volumes de dados em frações minúsculas de segundo.
* **Destaque Numérico:** O **Radix Sort** provou ser incrivelmente rápido para a ordenação de inteiros, chegando a superar o Quick Sort e o Merge Sort em cenários numéricos específicos, pois sua complexidade depende apenas da quantidade de dígitos, ignorando a ordem inicial dos dados.

> 📄 **Nota:** A documentação completa com todos os tempos de execução registrados encontra-se no arquivo PDF em anexo neste repositório.

## 🚀 Como Executar
1. Clone este repositório:
   ```bash
   git clone https://github.com/lucasffedrigo/analise-de-algoritmos
