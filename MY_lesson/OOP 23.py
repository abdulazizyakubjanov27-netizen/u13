

            elif a == '2' or a.lower() == 'magazine':
                title = input("Sarlavha: ")
                upc = input("UPC kodi: ")
                subject = input("Mavzu: ")
                volume = input("Volume: ")
                issue = input("Issue: ")
                m = Magazine(title, upc, subject, volume, issue)
                c1.add_item(m)


            elif a == '3' or a.lower() == 'dvd':
                title = input("Sarlavha: ")
                upc = input("UPC kodi: ")
                subject = input("Mavzu: ")
                actors = input("Aktorlar (vergul bilan): ").split(',')
                director = input("Rejissor: ")
                genre = input("Janr: ")
                d = DVD(title, upc, subject, actors, director, genre)
                c1.add_item(d)


            elif a == '4' or a.lower() == 'cd':
                title = input("Sarlavha: ")
                upc = input("UPC kodi: ")
                subject = input("Mavzu: ")
                artist = input("Ijrochi: ")
                cd = CD(title, upc, subject, artist)
                c1.add_item(cd)

            else:
                print("Noto‘g‘ri tanlov!")

        elif choice == '3':

            keyword = input("\nQidirilayotgan so‘zni kiriting: ")
            results = c1.search(keyword)
            if results:
                print(f"\n{len(results)} ta natija topildi:")
                for r in results:
                    print(r)
            else:
                print("Hech narsa topilmadi.")

        elif choice == '4' or choice == '':
            print('\nDasturni yakunlash.')
            print('Hayir salomat bo`ling!')
            break

        else:
            print("Noto‘g‘ri tanlov! Faqat 1,2,3,4.")


main()