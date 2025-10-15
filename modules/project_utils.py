import os

def get_params(nim_str):
    """
    Menghitung parameter jumlah thread, proses, dan data berdasarkan NIM.
    """
    last_two = int(nim_str[-2:])
    middle_two = int(nim_str[4:6])
    last_three = int(nim_str[-3:])
    
    num_threads = (last_two % 4) + 2
    num_processes = (middle_two % 3) + 2
    num_data = last_three * 10
    
    return num_threads, num_processes, num_data

def read_file(filepath):
    """
    Tugas I/O-Bound: Membaca konten dari sebuah file.
    Dijalankan oleh Threads.
    """
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            return f.read()
    except Exception:
        return ""

def analyze_content(text):
    """
    Tugas CPU-Bound: Menganalisis konten teks untuk menghitung statistik.
    Dijalankan oleh Processes.
    """
    word_count = len(text.split())
    vowels = "aeiouAEIOU"
    vowel_count = sum(1 for char in text if char in vowels)
    consonant_count = sum(1 for char in text if char.isalpha() and char not in vowels)
    return (word_count, vowel_count, consonant_count)

def run_sequential(file_list):
    """
    Menjalankan seluruh tugas secara sekuensial untuk mendapatkan waktu baseline.
    """
    total_results = {'word': 0, 'vowel': 0, 'consonant': 0}
    for filepath in file_list:
        content = read_file(filepath)
        if content:
            word_count, vowel_count, consonant_count = analyze_content(content)
            total_results['word'] += word_count
            total_results['vowel'] += vowel_count
            total_results['consonant'] += consonant_count
    return total_results