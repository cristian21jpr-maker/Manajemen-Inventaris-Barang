inventory = []
history = []

def main () :
    while True :
        print ('==========Manajemen Inventaris Barang==========\n')
        print ('1.tambah barang\n2.lihat seluruh barang\n3.cari barang berdasarkan nama\n4.hapus barang\n5.history\n6.keluar\n')
        try :
            pilihan = int(input('masukkan pilihan menu 1-6 : '))
        except ValueError :
            print ('input tidak valid!\n')
            continue
        match pilihan :
            case 1 :
                tambah_barang()
            case 2 :
                lihat_barang()
            case 3 :
                cari_barang()
            case 4 :
                hapus_barang()
            case 5 :
                sejarah()
            case 6:
                keluar()
            case _:
                print('input tidak valid!\n')
                continue
            
def tambah_barang() :
    barang = {}
    barang['nama'] = input('masukkan nama barang : ')
    try :
        barang['stok'] = int(input('masukkan jumlah stok : '))
    except ValueError :
        print('masukkan angka saja!\n')
        return
    try:
        barang['harga'] = int(input('masukkan harga : Rp.'))
    except ValueError :
        print('harga tidak valid\n')
        return
    konfirmasi = input('apakah mau dimasukkan ke inventaris? (y/n) : ')
    match konfirmasi.lower() :
        case 'y' :
            inventory.append(barang)
            print ('barang telah ditambahkan ke inventaris!\n')
        case 'n' :
            print ('barang tidak ditambahkan ke inventaris!\n')
        case _ :
            print ('input tidak valid!\n')

def lihat_barang() :
    if not inventory :
        print ('saat ini belum ada barang di inventaris!\n')
    else :
        for i,barang in enumerate(inventory,1) :
            print (f'barang ke-{i}')
            print (f'Nama Barang    : {barang['nama']}')
            print (f'Stok           : {barang['stok']}')
            print (f'Harga          : {barang['harga']}\n')

def cari_barang() :
    if not inventory :
        print ('saat ini belum ada barang di inventaris!\n')
    else :
        cari = input('masukkan nama barang : ')
        for barang in inventory :
            if cari == barang['nama'] :
                print (f'Nama Barang    : {barang['nama']}')
                print (f'Stok           : {barang['stok']}')
                print (f'Harga          : {barang['harga']}\n')
                break
        else :
            print ('barang tidak ditemukan!\n')

def hapus_barang() :
    if not inventory :
        print ('saat ini belum ada barang di inventaris!\n')
    else :
        cari = input('masukkan nama barang : ')
        for barang in inventory :
            if cari == barang['nama'] :
                print (f'Nama Barang    : {barang['nama']}')
                print (f'Stok           : {barang['stok']}')
                print (f'Harga          : {barang['harga']}\n')
                konfirmasi2 = input('apakah barang ini mau dihapus dari inventaris? (y/n) : ')
                match konfirmasi2.lower() :
                    case 'y' :
                        history.append(barang)
                        inventory.remove(barang)
                        print ('barang telah dihapus!\n')
                        break
                    case 'n' :
                        print ('barang tidak dihapus!\n')
                        break
                    case _ :
                        print ('input tidak valid!\n')
                        break
        else :
            print('barang tidak ditemukan!\n')

def sejarah() :
    if not history :
        print ('belum ada barang yang dihapus dari inventaris!\n')
    else :
        for i,barang in enumerate(history,1) :
            print (f'barang ke-{i}')
            print (f'Nama Barang    : {barang['nama']}')
            print (f'Stok           : {barang['stok']}')
            print (f'Harga          : {barang['harga']}\n')

def keluar() :
    keluar = input('apakah mau keluar? (y/n) : ')
    match keluar.lower() :
        case 'y' :
            print('aplikasi akan tertutup!\n')
            exit(0)
        case 'n' :
            print('----------------------------------------')
            return
        case _ :
            print ('input tidak valid!\n')
            return
        
main()
