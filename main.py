import time
import random
import os
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor, as_completed
import matplotlib

# Mengatur backend matplotlib agar tidak error di sistem tanpa GUI
matplotlib.use('Agg')

# Mengimpor fungsi-fungsi dari modul
from modules.project_utils import get_params, read_file, analyze_content, run_sequential
from modules.plotter import create_all_plots

# ===================================================================================
# KONFIGURASI
# ===================================================================================
NAMA = "ALIFA GUSTIA RAHMI" 
NIM = "237006014"

# Tentukan semua konfigurasi eksperimen yang ingin dijalankan di sini
EXPERIMENTS = [
    {'threads': 2, 'processes': 2},
    {'threads': 4, 'processes': 1},
    {'threads': 4, 'processes': 4},
    {'threads': 8, 'processes': 2},
    {'threads': 8, 'processes': 4},
]
# ===================================================================================

def run_parallel_experiment(num_threads, num_processes, file_list):
    """Menjalankan satu siklus eksperimen paralel dan mengembalikan waktunya."""
    start_time = time.perf_counter()
    
    file_contents = []
    with ThreadPoolExecutor(max_workers=num_threads) as executor:
        futures = [executor.submit(read_file, path) for path in file_list]
        for future in as_completed(futures):
            content = future.result()
            if content:
                file_contents.append(content)

    with ProcessPoolExecutor(max_workers=num_processes) as executor:
        futures = [executor.submit(analyze_content, content) for content in file_contents]
        for future in as_completed(futures):
            _ = future.result()
    
    end_time = time.perf_counter()
    return end_time - start_time

def main():
    # 1. Dapatkan parameter dari NIM
    nim_threads, nim_processes, num_data = get_params(NIM)
    nim_config = {'threads': nim_threads, 'processes': nim_processes, 'label': f"{nim_threads}T/{nim_processes}P (NIM)"}
    
    # Tambahkan konfigurasi NIM ke daftar eksperimen jika belum ada
    if {'threads': nim_threads, 'processes': nim_processes} not in EXPERIMENTS:
        EXPERIMENTS.append({'threads': nim_threads, 'processes': nim_processes})

    # 2. Setup folder dan data
    data_dir = "data"
    if not os.path.exists(data_dir): os.makedirs(data_dir)
    random.seed(int(NIM))
    print(f"Membuat {num_data} file data dummy...")
    for i in range(num_data):
        with open(os.path.join(data_dir, f"file_{i+1}.txt"), "w") as f:
            f.write(' '.join(random.choices(['a', 'b', 'c', 'd', 'e'], k=random.randint(200, 500))))
    file_list = [os.path.join(data_dir, f) for f in os.listdir(data_dir)]

    # 3. Tampilkan header
    print("-" * 60)
    print(f"Hybrid Project by: {NAMA} ({NIM})")
    print("-" * 60)

    # 4. Jalankan eksekusi sekuensial sekali untuk baseline
    print("Menjalankan versi sekuensial untuk baseline speedup...")
    time_sequential = time.perf_counter()
    run_sequential(file_list)
    total_time_sequential = time.perf_counter() - time_sequential
    print(f"Waktu sekuensial selesai: {total_time_sequential:.4f} detik\n")

    # 5. Loop melalui semua eksperimen dan kumpulkan hasilnya
    results_data = []
    print("Memulai eksperimen paralel untuk berbagai konfigurasi...")
    for config in EXPERIMENTS:
        t, p = config['threads'], config['processes']
        print(f"  -> Menguji konfigurasi: {t} Threads, {p} Processes...")
        
        total_time_parallel = run_parallel_experiment(t, p, file_list)
        speedup = total_time_sequential / total_time_parallel
        efficiency = (speedup / p) * 100
        
        is_nim_config = (t == nim_threads and p == nim_processes)
        label = f"{t}T/{p}P (NIM)" if is_nim_config else f"{t}T/{p}P"

        results_data.append({
            'label': label,
            'waktu': total_time_parallel,
            'speedup': speedup,
            'efisiensi': efficiency
        })

    # 6. Tampilkan tabel hasil di terminal
    print("\n" + "="*20 + " HASIL EKSPERIMEN LENGKAP " + "="*20)
    print(f"{'Konfigurasi':<15} | {'Waktu (s)':<12} | {'Speedup (x)':<12} | {'Efisiensi (%)':<15}")
    print("-" * 65)
    for res in sorted(results_data, key=lambda x: x['waktu']): # Diurutkan berdasarkan waktu tercepat
        print(f"{res['label']:<15} | {res['waktu']:<12.4f} | {res['speedup']:<12.4f} | {res['efisiensi']:<15.2f}")
    print("=" * 65)

    # 7. Buat semua grafik secara otomatis
    create_all_plots(results_data, nim_config)

if __name__ == "__main__":
    main()