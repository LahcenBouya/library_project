#step 1: setup
library = []
wishlist = []

#step 2: adding invidiual books
book_name = input("Enter the name of a book you own: ").lower()
library.append(book_name)

book_name = input("Enter the name of another book you own (or press 'enter' to skip ): ").lower()
if book_name:
    library.append(book_name)

print("\nyour library: ", library)

#step 3: managing the wishlist
book_name = input("Enter the name of a book you wish to have in the future: ").lower()
wishlist.append(book_name)

book_name = input("Enter the name of another book you wish to have (or press 'enter' to skip ): ").lower()
if book_name:
    wishlist.append(book_name)

print("\nyour wishlist: ", wishlist)

#step 4: merging wishlist into library
acquired_book = input("Enter the name of a book from your wishlist that you've acquired (or press 'enter' to skip): ").lower()
if acquired_book in wishlist:
    library.append(acquired_book)
    wishlist.remove(acquired_book)

print(f"updated library: {library}")
print(f"updated wishlist: {wishlist}")

#step 5: donating books
donated_book = input("enter the name of a book from your library you wish donate (or press 'enter' to skip): ").lower()
if donated_book in library:
    library.remove(donated_book)


print(f"final library after donations: {library}")
