import os

# Data insulin manusia (hapus spasi biar rapi)
human_insulin_clean = "malwmrllpl lallalwgpd paaafvnqhl cgshlvealy lvcgergffy tpktrreaed lqvgqvelgg gpgagslqpl alegslqkrg iveqcctsic slyqlenycn"
human_insulin_clean = human_insulin_clean.replace(" ", "")

print("Data insulin setelah dibersihkan:")
print(human_insulin_clean)

# Tempat penyimpanan sementara
temp_data = {
    "insulin-seq-clean": "",
    "binsulin-seq-clean": "",
    "cinsulin-seq-clean": "",
    "ainsulin-seq-clean": ""
}

# Masukkan karakter sesuai posisi
for idx, char in enumerate(human_insulin_clean):
    seq = idx + 1
    if seq <= 24:
        temp_data["insulin-seq-clean"] += char
    elif 25 <= seq <= 54:
        temp_data["binsulin-seq-clean"] += char
    elif 55 <= seq <= 89:
        temp_data["cinsulin-seq-clean"] += char
    else:
        temp_data["ainsulin-seq-clean"] += char

# Buat folder jika belum ada
folder_path = "asam_amino_clean"
os.makedirs(folder_path, exist_ok=True)

for key, d in temp_data.items():
    print("Panjang {} adalah {}". format(key, len(d)))
    with open("asam_amino_clean/{}.txt".format(key), "w") as text_file:
        text_file.write(d)
