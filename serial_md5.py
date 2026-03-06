import hashlib
import time
from multiprocessing import Pool

# Hash a ser quebrado
target_hash = "ca6ae33116b93e57b87810a27296fc36"

# Função para testar uma faixa de números
def check_range(args):
    start, end = args
    for i in range(start, end):
        senha = f"{i:09d}"  # garante 9 dígitos
        if hashlib.md5(senha.encode()).hexdigest() == target_hash:
            return senha
    return None

# Função para executar em paralelo
def run_parallel(num_threads):
    total = 1000000000
    chunk = total // num_threads
    ranges = [(i*chunk, (i+1)*chunk) for i in range(num_threads)]
    
    start_time = time.time()
    with Pool(num_threads) as pool:
        results = pool.map(check_range, ranges)
    end_time = time.time()
    
    for r in results:
        if r:
            print(f"Senha encontrada com {num_threads} threads:", r)
    
    tempo = end_time - start_time
    print(f"Tempo com {num_threads} threads: {tempo:.2f} s")
    return tempo

if __name__ == "__main__":
    tempos = {}
    
    # Serial (1 thread)
    print("Executando serial (1 thread)")
    tempos[1] = run_parallel(1)
    
    # Paralelo
    for t in [2, 4, 8, 12]:
        tempos[t] = run_parallel(t)
    
    # Calcular speedup e eficiência
    print("\nResumo de Speedup e Eficiência:")
    T_serial = tempos[1]
    print(f"{'Threads':>7} {'Tempo(s)':>10} {'Speedup':>10} {'Eficiência':>12}")
    for threads, tempo in tempos.items():
        speedup = T_serial / tempo
        eficiencia = speedup / threads
        print(f"{threads:>7} {tempo:>10.2f} {speedup:>10.2f} {eficiencia:>12.2f}")