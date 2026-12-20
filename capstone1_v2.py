loan_list = [{"id_loan": "001","nama": "elfajar", "besar_loan": 50000000, "tenor": 2, "bunga(%)": 10},
             {"id_loan": "002","nama": "pascal", "besar_loan": 100000000, "tenor": 4, "bunga(%)": 12}]


def see_data():

    while True:
        print( "-----------------------------")
        print( "LIHAT DATA LOAN")
        print( "-----------------------------")
        print( "1. Lihat list loan")
        print( "2. Search loan")
        print( "3. Kembali ke menu utama")

        pilih_menu = int(input("Pilih menu: ")) 
        print()

        if pilih_menu == 1:
            print(loan_list)
        elif pilih_menu == 2:
           search = input("Masukkan ID loan: ")
           cek = False
           print()

           for x in loan_list:
               if search == x["id_loan"]:
                   print("ID loan: ", x["id_loan"])
                   print("Nama nasabah: ", x["nama"])
                   print("Besar loan: ", x["besar_loan"])
                   print("Tenor: ", x["tenor"])
                   print("Bunga: ", x["bunga(%)"])
                   
                   cek = True
                   break
           if cek == False:
                print("Data tidak ditemukan")
        elif pilih_menu == 3:
                break
               

def add_data():

    while True:
        print( "-----------------------------")
        print( "TAMBAH DATA")
        print( "-----------------------------")
        print( "1. Tambahkan data")
        print( "2. Kembali ke menu utama")

        pilih_menu = int(input("Pilih menu: ")) 
        print()

        if pilih_menu == 1:
            inp_id_loan = input("Masukkan ID loan: ")
            duplikat = False


            for x in loan_list:
                if inp_id_loan == x["id_loan"]:
                    print("ID loan sudah terdaftar")
                    duplikat = True
                    break
                continue
            
            if duplikat == False:
                inp_nama = input("Masukkan nama: ")
                inp_besar_loan = int(input("Masukkan besar loan: "))
                inp_tenor = int(input("Masukkan tenor: "))
                inp_bunga = int(input("Masukkan bunga: "))

                print ("ID loan: ", inp_id_loan)
                print ("Nama: ",inp_nama)
                print ("Besar Loan: ",inp_besar_loan)
                print ("Tenor: ",inp_tenor)
                print ("Bunga: ",inp_bunga)

                data_baru = { "id_loan": inp_id_loan, "nama":inp_nama,"besar_loan":inp_besar_loan ,"tenor": inp_tenor, "bunga(%)": inp_bunga}

                loan_list.append(data_baru)
                print ("Data berhasil ditambah")           

        if pilih_menu == 2:
            break


def update_data():

    while True:
        print( "-----------------------------")
        print( "UPDATE DATA")
        print( "-----------------------------")
        print( "1. Update data loan")
        print( "2. Kembali ke menu utama")

        pilih_menu = int(input("Masukkan menu yang dituju: "))
        print()

        if pilih_menu == 1:
            search = input("Masukkan ID data yang diupdate: ")
            print()
            cek = False

            for x in loan_list:
               if search == x["id_loan"]:
                   print("ID loan: ", x["id_loan"])
                   print("Nama nasabah: ", x["nama"])
                   print("Besar Loan: ", x["besar_loan"])
                   print("Tenor: ", x["tenor"])
                   print("Bunga: ", x["bunga(%)"])
                   
                   cek = True
                   break
            if cek == False:
                print("Data tidak ditemukan")
                continue

            update_nama = input("Masukkan nama baru: ")
            update_besar_loan = int(input("Masukkan besar loan baru: "))
            update_tenor = int(input("Masukkan tenor baru: "))
            update_bunga = int(input("Masukkan bunga baru: "))

            x["nama"] = update_nama
            x["besar_loan"] = update_besar_loan
            x["tenor"] = update_tenor
            x["bunga(%)"] = update_bunga
            print()

            print("Data berhasil diubah")

        if pilih_menu == 2:
            break

def delete_data():
    while True:
        print( "-----------------------------")
        print( "HAPUS DATA")
        print( "-----------------------------")
        print( "1. Hapus data loan")
        print( "2. Kembali ke menu utama")

        pilih_menu = int(input("Masukkan menu yang dituju: "))
        print()

        if pilih_menu == 1:
            hapus = input("Masukkan ID yang ingin dihapus: ")
            cek = False

            for x in loan_list:
               if hapus == x["id_loan"]:
                   print("ID loan: ", x["id_loan"])
                   print("Nama nasabah: ", x["nama"])
                   print("Besar Loan", x["besar_loan"])
                   print("Tenor", x["tenor"])
                   print("Bunga: ", x["bunga(%)"])       
                   cek = True
                   break
            if cek == False:
                print("Data tidak ditemukan")
                continue

            print ("Apakah anda ingin menghapus data ini?(Y/N)")
            konfirmasi = input("")

            if konfirmasi.capitalize() == "Y":
                loan_list.remove(x)
                print("Data berhasil dihapus")
            elif konfirmasi.capitalize() == "N":
                print("Data tidak dihapus")

        if pilih_menu == 2:
            break


def main_menu ():

    while True:

        print( "-----------------------------")
        print( "MAIN MENU")
        print( "-----------------------------")
        print()
        print( "1. Lihat data loan")
        print( "2. Tambahkan data loan")
        print( "3. Update data loan")
        print( "4. Delete data loan")
        print( "5. Keluar")

        menu = int(input("Masukkan menu yang dituju: "))

        if menu == 1:
            see_data()
        elif menu == 2:
            add_data()
        elif menu == 3:
            update_data()
        elif menu == 4:
            delete_data()
        elif menu == 5:
            print ("Terima kasih")
            break

main_menu()