raw_input = "   nGuyen vaN aN  ;  2004   "

while True:

    print("\ HE THONG XU LY THANH VIEN ")
    print("1. Hien thi chuoi du lieu goc")
    print("2. Chuan hoa Ho ten va tinh Tuoi")
    print("3. Tao Ma ID va Email tu dong")
    print("4. Thoat chuong trinh")

    choice = input("Nhap lua chon cua ban (1-4): ").strip()

    if choice == "1":

        print("\nDu lieu goc:")
        print(raw_input)

    elif choice == "2":

        data = raw_input.split(";")

        full_name = data[0].strip().title()
        birth_year = data[1].strip()

        age = 2026 - int(birth_year)

        print("\n===== THONG TIN THANH VIEN =====")
        print("Ho ten:", full_name)
        print("Nam sinh:", birth_year)
        print("Tuoi:", age)

    elif choice == "3":

        data = raw_input.split(";")

        full_name = data[0].strip().title()
        birth_year = data[1].strip()

        name_parts = full_name.split()

        first_name = name_parts[0]
        middle_name = name_parts[1]
        last_name = name_parts[2]

        email = (
            first_name[0].lower()
            + middle_name[0].lower()
            + last_name.lower()
            + "@company.com"
        )

        member_id = last_name.upper() + birth_year[-2:]

        print(" THE THANH VIEN ")
        print(f"{'Ho ten:':15}{full_name}")
        print(f"{'Nam sinh:':15}{birth_year}")
        print(f"{'Email:':15}{email}")
        print(f"{'Ma ID:':15}{member_id}")

    elif choice == "4":

        print("Tam biet Hen gap lai")
        break

    else:

        print("Lua chon khong hop le, vui long nhap lai")