import matplotlib.pyplot as plt

def create_all_plots(results_data, nim_config):
    """
    Fungsi utama untuk membuat dan menyimpan semua grafik yang dibutuhkan.
    """
    print("\nMembuat grafik dari hasil eksperimen...")

    # --- Grafik 1: Waktu vs Konfigurasi ---
    labels = [res['label'] for res in results_data]
    times = [res['waktu'] for res in results_data]
    
    plt.figure(figsize=(12, 6))
    bars = plt.bar(labels, times, color='c', alpha=0.7)
    plt.ylabel('Waktu Eksekusi (detik)')
    plt.xlabel('Konfigurasi (Threads/Processes)')
    plt.title('Perbandingan Waktu Eksekusi per Konfigurasi')
    plt.grid(axis='y', linestyle='--', alpha=0.7)
    # Menandai konfigurasi NIM
    for bar, label in zip(bars, labels):
        if label == nim_config['label']:
            bar.set_color('orange')
    plt.legend([bars[0], plt.Rectangle((0,0),1,1,color='orange')], ['Konfigurasi Lain', 'Konfigurasi NIM'])
    plt.savefig('grafik_waktu_eksekusi.png')
    plt.close()

    # --- Grafik 2: Speedup vs Konfigurasi ---
    speedups = [res['speedup'] for res in results_data]
    
    plt.figure(figsize=(12, 6))
    bars = plt.bar(labels, speedups, color='skyblue', alpha=0.8)
    plt.ylabel('Speedup (x)')
    plt.xlabel('Konfigurasi (Threads/Processes)')
    plt.title('Perbandingan Speedup per Konfigurasi')
    plt.grid(axis='y', linestyle='--', alpha=0.7)
    # Menandai konfigurasi NIM
    for bar, label in zip(bars, labels):
        if label == nim_config['label']:
            bar.set_color('salmon')
    plt.legend([bars[0], plt.Rectangle((0,0),1,1,color='salmon')], ['Konfigurasi Lain', 'Konfigurasi NIM'])
    plt.savefig('grafik_speedup.png')
    plt.close()

    print("Grafik 'grafik_waktu_eksekusi.png' dan 'grafik_speedup.png' berhasil disimpan!")