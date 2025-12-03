 # kutubxona systemasi
#
# class Author:
#     def __init__(self, full_name, bio):
#         self.full_name = full_name
#         self.bio = bio
#
#
# class Book:
#     def __init__(self, name, author, year, genre, dds_number, isbn):
#         self.name = name
#         self.author = author
#         self.year = year
#         self.genre = genre
#         self.dds_number = dds_number
#         self.isbn = isbn
#
#
# class Catalog:
#     def __init__(self, name):
#         self.name = name
#         self.books = []
#
#     def add_book(self, book):
#         if isinstance(book, Book):
#             self.books.append(book)
#         else:
#             print('Book classini obiyeti emas')
#
#     def get_books(self):
#         for book1 in self.books:
#             self.book1 = book1
#             self.book2 = book2
#
#
#
# author1 = Author('Ibn Xaldun', """Ibn Xaldun Abduraxman Abu Zayd Ibn Muhammad (1332-yil 27-may, Tunis – 1406-yil 17-mart, Qohira) – arab tarixchisi va faylasufi. Ibn Rushdning izdoshi. 1349–1375-yillarda Tunis, Fes, Gʻarnota, Bujjoya (Jazoirda) hukmdorlari saroyida yuqori lavozimlarda ishlagan. 1382-yil Misrga kelib, mudarrislik qilgan, umrining oxirida molikiylar mazhabi qozisi boʻlgan.
# """)
# book1 = Book('Muqqadima', author1, 1389, 'siyosat', 2034, 1232323)
# book2 = Book('Muqqadima2', author1, 1399, 'siyosat', 2035, 1232123)
#
# c1 = Catalog('1-catalog')
#
# c1.add_book(book1)
# c1.add_book(book2)
# c1.add_book('sariq dev')
#
# print(c1.books)
# print(c1.get_books())
#
#
# class Author:
#     def __init__(self, full_name, bio):
#         self.full_name = full_name
#         self.bio = bio
#
#
# class Book:
#      def __init__(self, name, author, year, genre, adds_number, faol):
#          self.name = name
#          self.author = author
#          self.year = year
#          self.genre = genre
#          self.adds_number = adds_number
#          self.faol = faol
#
# class Catalog:
#     def __init__(self, name):
#         self.name = name
#         self.books = []
#
#     def add_book(self, book):
#         if isinstance(book, Book):
#             self.books.append(book)
#         else:
#             print("Book classining obyekti emas")
#
#         def get_books():
#             for book1 in self.books:
#                 self.book1 = book1
#                 self.book2 = book2
#
# author1 = Author('Ibn Xaldun', """Ibn Xaldun Abduraxman Abu Zayd Ibn Muhammad (1332-yil 27-may, Tunis – 1406-yil 17-mart, Qohira) – arab tarixchisi va faylasufi. Ibn Rushdning izdoshi. 1349–1375-yillarda Tunis, Fes, Gʻarnota, Bujjoya (Jazoirda) hukmdorlari saroyida yuqori lavozimlarda ishlagan. 1382-yil Misrga kelib, mudarrislik qilgan, umrining oxirida molikiylar mazhabi qozisi boʻlgan.
# # """)
# book1 = Book('Muqqadima', author1, 1389, 'siyosat', 2034, 1232323)
# book2 = Book('Muqqadima2', author1, 1399, 'siyosat', 2035, 1232123)
#
# c1 = Catalog('1-catalog')
#
# c1.add_book(book1)
# c1.add_book(book2)
# c1.add_book('sariq dev')
#
# print(c1.books)
# print(c1.get_books())

# tekshirish
#
# class Author:
#     def __init__(self, full_name, bio):
#         self.full_name = full_name
#         self.bio = bio
#
#
# class Book:
#     def __init__(self, name, author, year, genre, dds_number, isbn):
#         self.name = name
#         self.author = author
#         self.year = year
#         self.genre = genre
#         self.dds_number = dds_number
#         self.isbn = isbn
#
#
# class Catalog:
#     def __init__(self, name):
#         self.name = name
#         self.books = []
#
#     def add_book(self, book):
#         if isinstance(book, Book):
#             self.books.append(book)
#         else:
#             print("Book classining obyekti emas")
#
#     def get_books(self):
#         for book1 in self.books:
#             self.book1 = book1
#             self.book2 = book2
#
#
#
# author1 = Author('Ibn Xaldun', """Ibn Xaldun Abduraxman Abu Zayd Ibn Muhammad (1332-yil 27-may, Tunis – 1406-yil 17-mart, Qohira) – arab tarixchisi va faylasufi. Ibn Rushdning izdoshi. 1349–1375-yillarda Tunis, Fes, Gʻarnota, Bujjoya (Jazoirda) hukmdorlari saroyida yuqori lavozimlarda ishlagan. 1382-yil Misrga kelib, mudarrislik qilgan, umrining oxirida molikiylar mazhabi qozisi boʻlgan.
# """)
# book1 = Book('Muqqadima', author1, 1389, 'siyosat', 2034, 1232323)
# book2 = Book('Muqqadima2', author1, 1399, 'siyosat', 2035, 1232123)
#
# c1 = Catalog('1-catalog')
#
# c1.add_book(book1)
# c1.add_book(book2)
# c1.add_book('sariq dev')
#
# print(c1.books)
# print(c1.get_books())
#
# def main():
#     while True:
#         choice  = int(input('1.Kitoblar royxati\n2.kitob qoshish\n3.kitob qidirish\n4.Exit'))
#         add_book = int(input(" "))
#         c1.get_books += add_book
#         if c1.get_books >= add_book:
#             print(f"Qo'shimcha {c1.get_books} kitoblar bilan ulashganingiz uchun rahmat!!")
#             break
# def kitob_qidirish(qidiruv_nomi):
#     overall = []
#     for kitob in kitoblar:
#         if qidiruv_nomi.lower() in kitob["nom"].lower() or qidiruv_nomi.lower() in kitob["muallif"].lower():
#             overall.append(kitob)
#     return overall



















