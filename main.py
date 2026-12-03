import os

RECIPE = (
    "Golden Crust Fried Rice: mentega kuning telur asin, kerak renyah ala socarrat.\n"
    "400 g nasi jasmine, 2 telur, 150 g ayam, 100 g udang, 80 g polong-wortel, "
    "2 daun bawang, 3 bawang putih, 1 sdt jahe. "
    "Saus: 2 sdm kecap asin, 1 sdm saus tiram, 1 sdt kecap gelap, 1 sdt minyak wijen, "
    "1 sdt gula, 1/2 sdt lada putih. "
    "Mentega telur asin: 2 kuning telur asin hancur, 25 g mentega. "
    "Taburan: 1 sdm bawang merah goreng, 1 sdt bawang putih goreng.\n"
    "Wajan api besar, beri minyak. Telur orak-arik 30 detik, angkat. "
    "Ayam dan udang 2 menit. Bawang putih dan jahe 30 detik. Nasi 2 menit. "
    "Saus ke tepi wajan, aduk 1 menit. Mentega telur asin, aduk 1 menit. "
    "Kembalikan telur. Tekan nasi pipih, diam 90 detik tanpa disentuh. "
    "Pecah keraknya, aduk 30 detik. Sajikan.\n"
    "Variasi: Thai, nanas dadu, mede panggang ganti ayam-udang. "
    "Vegetarian: jamur, edamame, tahu asap, saus sama.\n"
    "Tips: nasi dingin semalaman, butir terpisah. "
    "Wajan berasap sebelum minyak masuk, smoky, tidak lembek. "
    "Jangan diaduk selama 90 detik kerak terbentuk."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(RECIPE)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
