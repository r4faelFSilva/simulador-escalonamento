"""
Simulador de Algoritmos de Escalonamento de Processos
Implementa: Round Robin (Circular) e SJF (Shortest Job First)
"""

class Processo:
    """Classe para representar um processo"""
    def __init__(self, id, tempo_burst):
        self.id = id
        self.tempo_burst = tempo_burst
        self.tempo_burst_restante = tempo_burst
        self.tempo_espera = 0
        self.tempo_retorno = 0
        self.tempo_inicio = -1
        self.tempo_termino = 0


def exibir_cabecalho(titulo):
    """Exibe cabeçalho formatado"""
    print("\n" + "=" * 70)
    print(f"{titulo:^70}")
    print("=" * 70)


def exibir_processos(processos):
    """Exibe informações dos processos"""
    print("\n📋 PROCESSOS CADASTRADOS:")
    print("-" * 50)
    print(f"{'Processo':<12} {'Tempo de Burst':<20}")
    print("-" * 50)
    for p in processos:
        print(f"P{p.id:<11} {p.tempo_burst:<20}")
    print("-" * 50)


def escalonamento_circular(processos, quantum):
    """
    Implementa o algoritmo Round Robin (Circular)
    Parâmetros:
        processos: lista de processos
        quantum: tempo de quantum para cada processo
    """
    exibir_cabecalho("ESCALONAMENTO CIRCULAR (ROUND ROBIN)")
    print(f"\n⏱️  Quantum definido: {quantum}")
    
    # Cria cópias dos processos para não alterar os originais
    fila = [Processo(p.id, p.tempo_burst) for p in processos]
    tempo_atual = 0
    sequencia_execucao = []
    gantt_chart = []
    
    print("\n🔄 EVOLUÇÃO DA EXECUÇÃO:")
    print("-" * 70)
    
    # Enquanto houver processos na fila
    while fila:
        processo = fila.pop(0)
        
        # Marca o tempo de início se for a primeira vez
        if processo.tempo_inicio == -1:
            processo.tempo_inicio = tempo_atual
        
        # Determina quanto tempo o processo vai executar
        tempo_execucao = min(quantum, processo.tempo_burst_restante)
        
        # Atualiza informações
        tempo_anterior = tempo_atual
        tempo_atual += tempo_execucao
        processo.tempo_burst_restante -= tempo_execucao
        
        # Registra no gráfico de Gantt
        gantt_chart.append((processo.id, tempo_anterior, tempo_atual))
        
        print(f"Tempo {tempo_anterior:2d}-{tempo_atual:2d}: Processo P{processo.id} "
              f"(restante: {processo.tempo_burst_restante})")
        
        # Se o processo terminou
        if processo.tempo_burst_restante == 0:
            processo.tempo_termino = tempo_atual
            processo.tempo_retorno = tempo_atual  # Tempo de chegada é 0
            processo.tempo_espera = processo.tempo_retorno - processo.tempo_burst
            sequencia_execucao.append(processo)
        else:
            # Processo volta para o final da fila
            fila.append(processo)
    
    print("-" * 70)
    
    # Exibe gráfico de Gantt
    exibir_gantt(gantt_chart)
    
    # Calcula e exibe métricas
    calcular_metricas(sequencia_execucao, tempo_atual)


def escalonamento_sjf(processos):
    """
    Implementa o algoritmo SJF (Shortest Job First) não preemptivo
    Parâmetros:
        processos: lista de processos
    """
    exibir_cabecalho("ESCALONAMENTO SJF (SHORTEST JOB FIRST)")
    
    # Ordena processos pelo tempo de burst (menor primeiro)
    processos_ordenados = sorted(processos, key=lambda x: x.tempo_burst)
    
    # Cria cópias dos processos
    fila = [Processo(p.id, p.tempo_burst) for p in processos_ordenados]
    tempo_atual = 0
    processos_concluidos = []
    gantt_chart = []
    
    print("\n📊 ORDEM DE EXECUÇÃO (do menor para o maior burst):")
    print("-" * 50)
    for p in fila:
        print(f"P{p.id}: {p.tempo_burst} unidades de tempo")
    print("-" * 50)
    
    print("\n🔄 EVOLUÇÃO DA EXECUÇÃO:")
    print("-" * 70)
    
    # Executa cada processo até completar
    for processo in fila:
        processo.tempo_inicio = tempo_atual
        tempo_anterior = tempo_atual
        tempo_atual += processo.tempo_burst
        processo.tempo_termino = tempo_atual
        
        # Calcula métricas
        processo.tempo_retorno = tempo_atual  # Tempo de chegada é 0
        processo.tempo_espera = processo.tempo_retorno - processo.tempo_burst
        
        # Registra no gráfico de Gantt
        gantt_chart.append((processo.id, tempo_anterior, tempo_atual))
        
        print(f"Tempo {tempo_anterior:2d}-{tempo_atual:2d}: Processo P{processo.id} "
              f"executado completamente")
        
        processos_concluidos.append(processo)
    
    print("-" * 70)
    
    # Exibe gráfico de Gantt
    exibir_gantt(gantt_chart)
    
    # Calcula e exibe métricas
    calcular_metricas(processos_concluidos, tempo_atual)


def exibir_gantt(gantt_chart):
    """Exibe gráfico de Gantt da execução"""
    print("\n📊 GRÁFICO DE GANTT:")
    print("-" * 70)
    
    # Linha superior
    linha_superior = "|"
    for processo_id, inicio, fim in gantt_chart:
        tamanho = fim - inicio
        linha_superior += f" P{processo_id} ".center(tamanho * 3) + "|"
    print(linha_superior)
    
    # Linha de tempo
    linha_tempo = "0"
    for _, inicio, fim in gantt_chart:
        tamanho = fim - inicio
        linha_tempo += " " * (tamanho * 3) + str(fim)
    print(linha_tempo)
    print("-" * 70)


def calcular_metricas(processos, tempo_total):
    """Calcula e exibe métricas de desempenho"""
    print("\n📈 MÉTRICAS DE CADA PROCESSO:")
    print("-" * 70)
    print(f"{'Processo':<12} {'T. Burst':<12} {'T. Espera':<12} {'T. Retorno':<12}")
    print("-" * 70)
    
    total_espera = 0
    total_retorno = 0
    
    for p in sorted(processos, key=lambda x: x.id):
        print(f"P{p.id:<11} {p.tempo_burst:<12} {p.tempo_espera:<12} "
              f"{p.tempo_retorno:<12}")
        total_espera += p.tempo_espera
        total_retorno += p.tempo_retorno
    
    print("-" * 70)
    
    # Calcula médias
    n_processos = len(processos)
    tempo_medio_espera = total_espera / n_processos
    tempo_medio_retorno = total_retorno / n_processos
    
    print("\n📊 RESUMO DAS MÉTRICAS:")
    print("-" * 70)
    print(f"⏱️  Tempo Total de Processamento: {tempo_total} unidades")
    print(f"⌛ Tempo Médio de Espera: {tempo_medio_espera:.2f} unidades")
    print(f"🔄 Tempo Médio de Retorno (Turnaround): {tempo_medio_retorno:.2f} unidades")
    print(f"📋 Número de Processos: {n_processos}")
    print("-" * 70)


def entrada_processos():
    """Função para entrada de dados dos processos"""
    processos = []
    
    print("\n" + "=" * 70)
    print("ENTRADA DE DADOS DOS PROCESSOS".center(70))
    print("=" * 70)
    
    while True:
        try:
            n_processos = int(input("\n🔢 Quantos processos deseja cadastrar? "))
            if n_processos <= 0:
                print("❌ Erro: O número deve ser maior que zero!")
                continue
            break
        except ValueError:
            print("❌ Erro: Digite um número válido!")
    
    print(f"\n📝 Cadastre os {n_processos} processos:")
    print("-" * 50)
    
    for i in range(n_processos):
        while True:
            try:
                tempo_burst = int(input(f"⏱️  Tempo de burst do Processo P{i+1}: "))
                if tempo_burst <= 0:
                    print("❌ Erro: O tempo deve ser maior que zero!")
                    continue
                processos.append(Processo(i+1, tempo_burst))
                break
            except ValueError:
                print("❌ Erro: Digite um número válido!")
    
    return processos


def main():
    """Função principal do programa"""
    print("\n" + "=" * 70)
    print("SIMULADOR DE ESCALONAMENTO DE PROCESSOS".center(70))
    print("=" * 70)
    print("\n🎯 Este programa simula algoritmos de escalonamento:")
    print("   1. Round Robin (Circular) - Preemptivo")
    print("   2. SJF (Shortest Job First) - Não Preemptivo")
    
    # Entrada dos processos
    processos = entrada_processos()
    
    # Exibe processos cadastrados
    exibir_processos(processos)
    
    # Round Robin
    while True:
        try:
            quantum = int(input("\n⏱️  Digite o valor do QUANTUM para Round Robin: "))
            if quantum <= 0:
                print("❌ Erro: O quantum deve ser maior que zero!")
                continue
            break
        except ValueError:
            print("❌ Erro: Digite um número válido!")
    
    escalonamento_circular(processos, quantum)
    
    # SJF
    input("\n\n⏸️  Pressione ENTER para ver o escalonamento SJF...")
    escalonamento_sjf(processos)
    
    print("\n\n✅ Simulação concluída com sucesso!")
    print("=" * 70)


if __name__ == "__main__":
    main()