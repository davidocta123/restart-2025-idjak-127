preproinsulin_clean = "malwmrllpl lallalwgpdp paaafvnqhl cgshlvealy lvcgergffy tpktreared lqvgaqvelgg gpgagslqpl alegslqkrg iveqcctsic slyqlenycn"

# Hilangkan spasi
preproinsulin_clean = preproinsulin_clean.replace(" ", "")

# Buat file sesuai bagian urutan
for idx, char in enumerate(preproinsulin_clean):
    if idx <= 24:  # Signal peptide
        with open("lsinsulin-seq-clean.txt", "a") as f:
            f.write(char)
    elif idx >= 25 and idx <= 54:  # B-chain
        with open("binsulin-seq-clean.txt", "a") as f:
            f.write(char)
    elif idx >= 55 and idx <= 89:  # C-peptide
        with open("cinsulin-seq-clean.txt", "a") as f:
            f.write(char)
    elif idx >= 90:  # A-chain
        with open("ainsulin-seq-clean.txt", "a") as f:
            f.write(char)