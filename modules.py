def degerlendir(tahmin: str, gizli_sayi: str, digits:int= 4) -> str:
    sonuc = ""
    matched_secret = [False] * digits
    matched_guess = [False] * digits

    # 1) Önce aynı pozisyondaki (+) eşleşmeleri bul ve işaretle
    for i in range(digits):
        if tahmin[i] == gizli_sayi[i]:
            sonuc += "➕"
            matched_secret[i] = True
            matched_guess[i] = True

    # 2) Sonra kalan tahmin rakamları için yanlış pozisyondaki (-) eşleşmeleri bul
    for i in range(digits):
        if not matched_guess[i]:
            for j in range(digits):
                if not matched_secret[j]:
                    if tahmin[i] == gizli_sayi[j]:
                        sonuc += "➖"
                        matched_secret[j] = True
                        matched_guess[i] = True
                        break

    return tahmin, sonuc if sonuc else "0"

if __name__ == "__main__":
    pass