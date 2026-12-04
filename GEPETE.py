#DEFINISI DAN SPESIFIKASI TYPE


type Aktivitas = tuple[int, str, int | str]
type Riwayat = tuple[Aktivitas, ...]
type Akun = tuple[int, str, str, int, int, int, int, int, int, int, int, int, Riwayat]
type DaftarAkun = tuple[Akun, ...]
type Hasil = tuple[bool, str, Akun | DaftarAkun | None]

#DEFINISI DAN SPESIFIKASI KONSTRUKTOR


def harga_paket(): return 500000
def kuota_gratis(): return 1000
def kuota_premium(): return 100000
def masa_paket(): return 1
def periode_penggunaan(): return 5
def batas_kupon_paket(): return 1
def batas_total_kupon_paket(): return 5
def batas_kupon_reset(): return 5
def target_rangkaian_bulan(): return 5
def target_rangkaian_periode(): return 5
def biaya_per_karakter(): return 5
def paket_gratis(): return "gratis"
def paket_premium(): return "premium"
def status_berhasil(): return "berhasil"
def nol(): return 0
def riwayat_kosong(): return ()
def jam_bulan(): return 720
def jam_masa_paket(): return masa_paket() * jam_bulan()


def konso(e, L): return (e,) + L


def konsi(L, e):
    if isEmpty(L): return (e,)
    return konso(head(L), konsi(tail(L), e))


def konsli(L1, L2):
    if isEmpty(L1): return L2
    return konso(head(L1), konsli(tail(L1), L2))


def konslo(L1, L2): return konsli(L2, L1)



def panjang(teks):
    if isEmpty(teks): return 0
    return 1 + panjang(tail(teks))


def angka_ke_teks(angka):
    if angka < 0: return "-" + angka_ke_teks(-angka)
    if angka < 10: return chr(ord("0") + angka)
    return angka_ke_teks(angka // 10) + angka_ke_teks(angka % 10)


def ulang_teks(teks, jumlah):
    if jumlah <= 0: return ""
    return teks + ulang_teks(teks, jumlah - 1)


def minimum(a, b): return a if a <= b else b

def minimum_tiga(a, b, c): return minimum(a, minimum(b, c))




def buat_akun(id_akun, nama, paket, kuota, kupon_paket, kupon_reset,
              rangkaian_bulan, rangkaian_periode, total_waktu,
              waktu_periode, waktu_paket, total_kupon_paket, riwayat):
    return (id_akun, nama, paket, kuota, kupon_paket, kupon_reset,
            rangkaian_bulan, rangkaian_periode, total_waktu,
            waktu_periode, waktu_paket, total_kupon_paket, riwayat)


##DEFINISI DAN SPESIFIKASI SELEKTOR

def isEmpty(s): return s == () or s == ""


def head(s): return s[0]


def tail(s): return s[1:]


def firstelement(s): return head(s)


def take_id(a): return firstelement(a)
def take_nama(a): return take_id(tail(a))
def take_paket(a): return take_nama(tail(a))
def take_kuota(a): return take_paket(tail(a))
def take_kupon_paket(a): return take_kuota(tail(a))
def take_kupon_reset(a): return take_kupon_paket(tail(a))
def take_rangkaian_bulan(a): return take_kupon_reset(tail(a))
def take_rangkaian_periode(a): return take_rangkaian_bulan(tail(a))
def take_total_waktu(a): return take_rangkaian_periode(tail(a))
def take_waktu_periode(a): return take_total_waktu(tail(a))
def take_waktu_paket(a): return take_waktu_periode(tail(a))
def take_total_kupon_paket(a): return take_waktu_paket(tail(a))
def take_riwayat(a): return take_total_kupon_paket(tail(a))




def set_field(a, indeks, nilai):
    if indeks == 0: return konso(nilai, tail(a))
    return konso(head(a), set_field(tail(a), indeks - 1, nilai))


def set_paket(a, v): return set_field(a, 2, v)
def set_kuota(a, v): return set_field(a, 3, v)
def set_kupon_paket(a, v): return set_field(a, 4, v)
def set_kupon_reset(a, v): return set_field(a, 5, v)
def set_rangkaian_bulan(a, v): return set_field(a, 6, v)
def set_rangkaian_periode(a, v): return set_field(a, 7, v)
def set_total_waktu(a, v): return set_field(a, 8, v)
def set_waktu_periode(a, v): return set_field(a, 9, v)
def set_waktu_paket(a, v): return set_field(a, 10, v)
def set_total_kupon_paket(a, v): return set_field(a, 11, v)


def reset_periode(a):
    return set_waktu_periode(set_rangkaian_periode(a, nol()), nol())


# #DEFINISI DAN SPESIFIKASI PREDIKAT

def akun_gratis(a): return take_paket(a) == paket_gratis()
def akun_premium(a): return take_paket(a) == paket_premium()
def owning_kupon_paket(a): return take_kupon_paket(a) > nol()
def owning_kupon_reset(a): return take_kupon_reset(a) > nol()
def kapasitas_kuota(a): return kuota_gratis() if akun_gratis(a) else kuota_premium()
def kuota_full(a): return take_kuota(a) == kapasitas_kuota(a)




def cek_registered_id(daftar, id_akun):
    if isEmpty(daftar): return False
    if take_id(firstelement(daftar)) == id_akun: return True
    return cek_registered_id(tail(daftar), id_akun)


def add_akun(daftar, akun_baru): return konsi(daftar, akun_baru)


def cari_akun(daftar, id_akun):
    if isEmpty(daftar): return None
    if take_id(firstelement(daftar)) == id_akun: return firstelement(daftar)
    return cari_akun(tail(daftar), id_akun)


def jumlah_akun(daftar):
    if isEmpty(daftar): return 0
    return 1 + jumlah_akun(tail(daftar))


def simpan_akun(daftar, akun_baru):
    if isEmpty(daftar): return ()
    if take_id(firstelement(daftar)) == take_id(akun_baru):
        return konso(akun_baru, tail(daftar))
    return konso(firstelement(daftar), simpan_akun(tail(daftar), akun_baru))




def add_riwayat(a, aktivitas):
    return set_field(a, 12, konsi(take_riwayat(a), aktivitas))


def catat(a, jenis, detail=""):
    return add_riwayat(a, (take_total_waktu(a), jenis, detail))


def detail_riwayat_ke_teks(detail):
    if detail == "": return ""
    if detail == 0: return "0"
    return angka_ke_teks(detail)


def tampilkan_riwayat(riwayat):
    if isEmpty(riwayat): return ""
    return (angka_ke_teks(firstelement(firstelement(riwayat))) + " | "
            + firstelement(tail(firstelement(riwayat))) + " | "
            + detail_riwayat_ke_teks(firstelement(tail(tail(firstelement(riwayat))))) + "\n"
            + tampilkan_riwayat(tail(riwayat)))




def registrasi_akun(id_akun, nama):
    return buat_akun(id_akun, nama, paket_gratis(), kuota_gratis(),
                     nol(), nol(), nol(), nol(), nol(), nol(), nol(),
                     nol(), riwayat_kosong())


def registrasi(daftar, id_akun, nama):
    if nama == "": return (False, "Nama tidak boleh kosong", daftar)
    if cek_registered_id(daftar, id_akun):
        return (False, "ID sudah digunakan", daftar)
    return (True, "Registrasi berhasil", add_akun(daftar, registrasi_akun(id_akun, nama)))


def login(daftar, id_akun):
    if cek_registered_id(daftar, id_akun):
        return (True, "Login berhasil", cari_akun(daftar, id_akun))
    return (False, "ID tidak terdaftar", None)




def cek_nominal_pembayaran(nominal): return nominal == harga_paket()


def jadikan_premium(a):
    return set_waktu_paket(
        set_rangkaian_bulan(
            set_kuota(set_paket(reset_periode(a), paket_premium()), kuota_premium()),
            nol()), nol())


def aktivasi_premium(a, nominal, status):
    if akun_premium(a): return (False, "Paket premium masih aktif", a)
    if status != status_berhasil(): return (False, "Pembayaran belum berhasil", a)
    if not cek_nominal_pembayaran(nominal):
        return (False, "Nominal pembayaran tidak sesuai", a)
    return (True, "Paket premium berhasil diaktifkan",
            catat(jadikan_premium(a), "aktivasi_premium", nominal))


def kembali_gratis(a):
    return set_waktu_paket(
        set_rangkaian_bulan(
            set_kuota(set_paket(reset_periode(a), paket_gratis()), kuota_gratis()),
            nol()), nol())


def ganti_paket(a, paket_baru):
    if paket_baru == take_paket(a): return (False, "Paket tersebut sedang aktif", a)
    if paket_baru == paket_gratis():
        return (True, "Berhasil beralih ke paket gratis", catat(kembali_gratis(a), "ke_gratis"))
    if paket_baru == paket_premium():
        return (False, "Paket premium harus dibeli atau memakai kupon", a)
    return (False, "Paket tidak dikenal", a)




def hitung_karakter(pesan): return panjang(pesan)
def buat_jawaban(pesan): return ulang_teks("ABCD", hitung_karakter(pesan))
def hitung_kuota_chat(pesan): return biaya_per_karakter() * hitung_karakter(pesan)


def kirim_chat(a, pesan):
    if hitung_kuota_chat(pesan) == 0:
        return (False, "Pesan kosong tidak dapat dikirim", a)
    if hitung_kuota_chat(pesan) > take_kuota(a):
        return (False, "Kuota tidak mencukupi", a)
    return (True, buat_jawaban(pesan),
            catat(set_kuota(a, take_kuota(a) - hitung_kuota_chat(pesan)),
                  "chat", hitung_kuota_chat(pesan)))




def tambah_rangkaian_bulan(a):
    return set_rangkaian_bulan(a, take_rangkaian_bulan(a) + 1)


def cek_bonus_paket(a):
    return take_rangkaian_bulan(a) >= target_rangkaian_bulan()


def tambah_kupon_paket(a):
    if (take_kupon_paket(a) < batas_kupon_paket()
            and take_total_kupon_paket(a) < batas_total_kupon_paket()):
        return set_rangkaian_bulan(
            set_total_kupon_paket(
                set_kupon_paket(a, take_kupon_paket(a) + 1),
                take_total_kupon_paket(a) + 1), nol())
    return set_rangkaian_bulan(a, nol())


def reedem_kupon_paket(a):
    if not akun_gratis(a): return (False, "Kupon hanya untuk paket gratis", a)
    if not owning_kupon_paket(a): return (False, "Tidak memiliki kupon paket", a)
    return (True, "Premium aktif melalui kupon",
            catat(jadikan_premium(
                set_kupon_paket(a, take_kupon_paket(a) - 1)),
                "redeem_kupon_paket"))




def tambah_rangkaian_periode(a):
    return set_rangkaian_periode(a, take_rangkaian_periode(a) + 1)


def cek_bonus_reset(a):
    return take_rangkaian_periode(a) >= target_rangkaian_periode()


def tambah_reset_kupon(a):
    return set_rangkaian_periode(
        set_kupon_reset(a, minimum(take_kupon_reset(a) + 1, batas_kupon_reset())),
        nol())


def reedem_kupon_reset(a):
    if not owning_kupon_reset(a): return (False, "Tidak memiliki kupon reset", a)
    if kuota_full(a): return (False, "Kuota masih penuh", a)
    return (True, "Kuota berhasil dipulihkan",
            catat(reset_periode(pulihkan_kuota(
                set_kupon_reset(a, take_kupon_reset(a) - 1))), "redeem_kupon_reset"))




def pulihkan_kuota(a): return set_kuota(a, kapasitas_kuota(a))


def periksa_masa_premium(a):
    if akun_premium(a) and take_waktu_paket(a) >= jam_masa_paket():
        return catat(kembali_gratis(a), "premium_berakhir")
    return a


def hitung_rangkaian_periode(a):
    if take_kuota(a) > nol(): return tambah_rangkaian_periode(a)
    return set_rangkaian_periode(a, nol())


def beri_bonus_reset(a):
    if cek_bonus_reset(a): return tambah_reset_kupon(a)
    return a


def proses_periode_penggunaan(a):
    return catat(
        set_waktu_periode(
            pulihkan_kuota(beri_bonus_reset(hitung_rangkaian_periode(a))),
            nol()),
        "periode_berakhir")


def beri_bonus_paket(a):
    if cek_bonus_paket(a): return tambah_kupon_paket(a)
    return a


def proses_bulan_gratis(a):
    return catat(
        set_waktu_paket(
            set_kuota(
                reset_periode(beri_bonus_paket(tambah_rangkaian_bulan(a))),
                kuota_gratis()),
            nol()),
        "bulan_gratis_berakhir")


def proses_akhir_bulan(a):
    if akun_premium(a): return periksa_masa_premium(a)
    return proses_bulan_gratis(a)


def tambah_waktu(a, jam):
    return set_waktu_paket(
        set_waktu_periode(
            set_total_waktu(a, take_total_waktu(a) + jam),
            take_waktu_periode(a) + jam),
        take_waktu_paket(a) + jam)


def cek_akhir_periode(a):
    if take_waktu_periode(a) >= periode_penggunaan():
        return proses_periode_penggunaan(a)
    return a


def cek_akhir_bulan(a):
    if take_waktu_paket(a) >= jam_masa_paket(): return proses_akhir_bulan(a)
    return a


def proses_batas_waktu(a):
    return cek_akhir_bulan(cek_akhir_periode(a))


def langkah_waktu(a, sisa):
    return minimum_tiga(sisa,
                        periode_penggunaan() - take_waktu_periode(a),
                        jam_masa_paket() - take_waktu_paket(a))


def maju_langkah(a, sisa, langkah):
    return maju_rekursif(proses_batas_waktu(tambah_waktu(a, langkah)), sisa - langkah)


def maju_rekursif(a, sisa):
    if sisa == 0: return a
    if sisa > jam_bulan():
        return maju_rekursif(maju_rekursif(a, sisa // 2), sisa - sisa // 2)
    return maju_langkah(
        proses_batas_waktu(a), sisa,
        langkah_waktu(proses_batas_waktu(a), sisa))


def maju(a, jumlah_jam):
    if jumlah_jam < 0: return (False, "Waktu tidak bisa dimundurkan", a)
    return (True, "Waktu berhasil dimajukan " + angka_ke_teks(jumlah_jam) + " jam",
            maju_rekursif(a, jumlah_jam))




def show_kuota(a):
    return "Kuota: " + angka_ke_teks(take_kuota(a)) + " / " + angka_ke_teks(kapasitas_kuota(a))


def show_kupon(a):
    return ("Kupon paket: " + angka_ke_teks(take_kupon_paket(a))
            + " (total diperoleh " + angka_ke_teks(take_total_kupon_paket(a)) + "/5)\n"
            + "Rangkaian bulan gratis: " + angka_ke_teks(take_rangkaian_bulan(a)) + "/5\n"
            + "Kupon reset: " + angka_ke_teks(take_kupon_reset(a)) + "/5\n"
            + "Rangkaian periode: " + angka_ke_teks(take_rangkaian_periode(a)) + "/5")


def show_riwayat(a): return tampilkan_riwayat(take_riwayat(a))


def show_account_information(a):
    return ("ID: " + angka_ke_teks(take_id(a)) + "\n"
            + "Nama: " + take_nama(a) + "\n"
            + "Paket: " + take_paket(a) + "\n"
            + show_kuota(a) + "\n" + show_kupon(a) + "\n"
            + "Total waktu: " + angka_ke_teks(take_total_waktu(a)) + " jam")


def show_daftar_akun(daftar):
    if isEmpty(daftar): return ""
    return ("- " + angka_ke_teks(take_id(firstelement(daftar))) + " | "
            + take_nama(firstelement(daftar)) + " | " + take_paket(firstelement(daftar)) + "\n"
            + show_daftar_akun(tail(daftar)))




def data_skenario():
    return konso(registrasi_akun(101, "Budi"), konso(registrasi_akun(102, "Sinta"), ()))


# APLIKASI

def garis(simbol): return ulang_teks(simbol, 56)


def judul_bagian(teks):
    return "\n" + garis("=") + "\n " + teks + "\n" + garis("=")


def judul_kasus(nomor, deskripsi):
    return "\n[" + angka_ke_teks(nomor) + "] " + deskripsi + "\n" + garis("-")


def teks_status(berhasil): return "BERHASIL" if berhasil else "GAGAL"


def teks_hasil(hasil):
    return "Status : " + teks_status(hasil[0]) + "\nPesan  : " + hasil[1]


def gabung_detail(detail):
    if detail == "": return ""
    return "\n" + detail


def laporan(nomor, deskripsi, hasil, detail):
    return (judul_kasus(nomor, deskripsi) + "\n"
            + teks_hasil(hasil) + gabung_detail(detail(hasil)))


# --- Pemilih detail tambahan (menerima Hasil, mengembalikan teks) -------

def tanpa_detail(h): return ""
def detail_daftar(h): return "Daftar akun:\n" + show_daftar_akun(h[2])[:-1]
def detail_akun(h): return show_account_information(h[2])
def detail_kuota(h): return show_kuota(h[2])
def detail_paket(h): return "Paket  : " + take_paket(h[2])
def detail_paket_kuota(h): return detail_paket(h) + "\n" + show_kuota(h[2])
def detail_paket_kupon(h): return detail_paket(h) + "\n" + show_kupon(h[2])


def detail_akun_riwayat(h):
    return (show_account_information(h[2])
            + "\n\nRiwayat (waktu | aktivitas | detail):\n"
            + show_riwayat(h[2])[:-1])


# --- Data uji ------------------------------------------------------------

def akun_budi(): return cari_akun(data_skenario(), 101)
def akun_cici(): return registrasi_akun(101, "Cici")
def akun_cici_kuota_500(): return set_kuota(akun_cici(), 500)
def akun_premium_baru(): return aktivasi_premium(akun_budi(), harga_paket(), status_berhasil())[2]


# --- Skenario -------------------------------------------------------------

print(judul_bagian("SIMULASI SISTEM LANGGANAN CHATBOT"))


print(judul_bagian("BAGIAN 1 : REGISTRASI DAN LOGIN"))

print(laporan(1, "Registrasi dengan ID yang sudah dipakai",
              registrasi(data_skenario(), 101, "Cici"), detail_daftar))

print(laporan(2, "Login dengan ID terdaftar (101)",
              login(data_skenario(), 101), detail_akun))

print(laporan(3, "Login dengan ID tidak terdaftar (999)",
              login(data_skenario(), 999), tanpa_detail))


print(judul_bagian("BAGIAN 2 : CHAT DAN KUOTA"))

print(laporan(4, "Kirim pesan \"halo\" (4 karakter x 5 = 20 kuota)",
              kirim_chat(akun_budi(), "halo"), detail_kuota))

print(laporan(5, "Kirim pesan kosong",
              kirim_chat(akun_budi(), ""), tanpa_detail))


print(judul_bagian("BAGIAN 3 : PAKET PREMIUM"))

print(laporan(6, "Aktivasi premium dengan nominal sesuai (500000)",
              aktivasi_premium(akun_budi(), harga_paket(), status_berhasil()),
              detail_paket_kuota))

print(laporan(7, "Aktivasi premium dengan nominal salah (100000)",
              aktivasi_premium(akun_budi(), 100000, status_berhasil()),
              tanpa_detail))

print(laporan(8, "Premium berakhir otomatis setelah 720 jam (1 bulan)",
              maju(akun_premium_baru(), jam_masa_paket()), detail_paket))


print(judul_bagian("BAGIAN 4 : PENUKARAN KUPON"))

print(laporan(9, "Tukar kupon paket (akun gratis, punya 1 kupon)",
              reedem_kupon_paket(set_kupon_paket(akun_cici(), 1)),
              detail_paket_kupon))

print(laporan(10, "Tukar kupon reset (kuota 500, punya 1 kupon)",
              reedem_kupon_reset(set_kupon_reset(akun_cici_kuota_500(), 1)),
              detail_kuota))


print(judul_bagian("BAGIAN 5 : INFORMASI AKUN DAN WAKTU"))

print(laporan(11, "Tampilkan informasi akun baru",
              (True, "Informasi akun ditampilkan", registrasi_akun(103, "Budi")),
              detail_akun))

print(laporan(12, "Majukan waktu 70 jam pada akun baru (yanto)",
              maju(registrasi_akun(108, "yanto"), 70), detail_akun_riwayat))
