                                      #library
owned_book_now = input("Enter a book you own now \n").lower()
another_book_owned_now = input("Enter another book you own now or press Enter to skip \n").lower()

if another_book_owned_now == "":
    current_library = []
    current_library.append(owned_book_now)
else: 
    current_library = []
    current_library.append(owned_book_now)
    current_library.append(another_book_owned_now)
    
wished_book = input("Enter a book you would like to have in the future: \n").lower()
another_wished_book = input("Enter another book you would like to have in the future or press Enter to skip: \n").lower()

if another_wished_book == "":
    wish_list = []
    wish_list.append(wished_book)
else:
    wish_list = []
    wish_list.append(wished_book)
    wish_list.append(another_wished_book)
    
obtained_book_from_wish_list = input("Enter a book you already obtained from your wish list or press Enter to skip \n").lower()

if obtained_book_from_wish_list == "":
  pass
else:
    if obtained_book_from_wish_list in wish_list:
        wish_list.remove(obtained_book_from_wish_list)
    current_library.append(obtained_book_from_wish_list)
    
donated_book = input("Enter a book you  would like to donate or press Enter to skip \n").lower()

if donated_book == "":
   pass
else:
     if donated_book in current_library:
        current_library.remove(donated_book)

print(f"Your current library has {current_library}")
print(f"Your wish list has {wish_list}")
                                                      