    #normative: 8
products = {
        'adrenaline': {'narxi': 200, 'soni': 20},
        'coca-cola': {'narxi': 10000, 'soni': 30},
        'morojniy': {'narxi': 20000, 'soni': 10},
        'non': {'narxi': 5000, 'soni': 200}
    }

def clean_name(name: str) -> str:
        return name.strip().lower()
def to_positive_int(value: str):
        try:
            n = int(value)
            if n > 0:
                return n
        except:
            pass
        return None

def add_product(products: dict, name: str, price: str, qty: str) -> str:
        name_clean = clean_name(name)
        price_n = to_positive_int(price)
        qty_n = to_positive_int(qty)

        if price_n is None or qty_n is None:
            return "Xato: narx va soni ijobiy butun son bo'lishi kerak."

        if name_clean in products:
            products[name_clean]['soni'] += qty_n
            return f"OK: mavjud mahsulotga {qty_n} dona qo'shildi. Yangi soni: {products[name_clean]['soni']}."
        else:
            products[name_clean] = {'narxi': price_n, 'soni': qty_n}
            return "OK: yangi mahsulot qo'shildi."

def remove_product(products: dict, name: str, qty: str) -> str:
        name_clean = clean_name(name)
        qty_n = to_positive_int(qty)
        if qty_n is None:
            return "Xato: miqdor ijobiy butun son bo'lishi kerak."
        if name_clean not in products:
            return "Mahsulot topilmadi."
        available = products[name_clean]['soni']
        if available < qty_n:
            return f"Zaxira yetarli emas. Mavjud: {available} dona, so'rov: {qty_n} dona."
        products[name_clean]['soni'] -= qty_n
        return f"OK. Sotib olindi. Qolgan soni: {products[name_clean]['soni']}."
def list_products(products: dict) -> str:
        lines = []
        header = f"{'NOM':20} | {'NARXI':>10} | {'SONI':>6} | {'JAMI':>12}"
        sep = "-" * len(header)
        lines.append(header)
        lines.append(sep)
        total_sum_all = 0
        for name, info in products.items():
            narxi = info['narxi']
            soni = info['soni']
            jami = narxi * soni
            total_sum_all += jami
            lines.append(f"{name:20} | {narxi:10d} | {soni:6d} | {jami:12d}")
        lines.append(sep)
        lines.append(f"{'Umumiy summa:':20} {total_sum_all} so'm")
        return "\n".join(lines)
def main():
        print("=== Mini omborxona CLI ===")
        while True:
            print("\nMenyu:")
            print("1. Mahsulot qo'shish")
            print("2. Mahsulot olib chiqish (sotib olish)")
            print("3. Mahsulotlar ro'yxati")
            print("0. Chiqish")
            choice = input("Tanlov (0/1/2/3): ").strip()
            if choice == "0":
                print("Dasturdan chiqildi.")
                break
            elif choice == "1":
                nom = input("Mahsulot nomi: ")
                narx = input("Narxi (butun so'm): ")
                soni = input("Soni (butun dona): ")
                result = add_product(products, nom, narx, soni)
                print(result)
            elif choice == "2":
                nom = input("Mahsulot nomi: ")
                miqdor = input("Miqdor (dona): ")
                result = remove_product(products, nom, miqdor)
                print(result)
            elif choice == "3":
                print(list_products(products))
            else:
                print("Noto'g'ri tanlov. Iltimos 0,1,2 yoki 3 kiriting.")
if __name__ == "__main__":
        main()