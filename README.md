📋 O que o código faz:

Linguagem: Python
Estruturas de dados:

Classe Processo
Listas/vetores para armazenar processos
Funções bem organizadas


Entrada dinâmica: Nenhum valor fixo - o usuário define tudo
Métricas calculadas:

⏱️ Tempo de espera de cada processo
🔄 Tempo de retorno (turnaround) de cada processo
📊 Tempo médio de espera
📊 Tempo médio de turnaround
⏰ Tempo total de processador

Evolução do algoritmo: Mostra passo a passo a execução com gráfico de Gantt

📊 Algoritmos implementados:
1️⃣ Round Robin (Circular)

Preemptivo com quantum
Cada processo executa no máximo o tempo do quantum
Processos voltam ao final da fila se não terminarem

2️⃣ SJF (Shortest Job First)

Não preemptivo
Ordena processos pelo menor tempo de burst
Executa cada processo completamente antes do próximo


📈 Saída do programa:

📋 Lista de processos cadastrados
🔄 Evolução temporal da execução
📊 Gráfico de Gantt visual
📈 Tabela com métricas individuais
📊 Resumo estatístico completo

🔧 Como usar:
  python escalonador.py

