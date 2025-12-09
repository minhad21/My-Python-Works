book = []
book.append("emon")
book.append("minhad")
book.append("lamiya")
print(book)
print("now the top book is = ",book[-1])

book.pop()
print(book)
print("now the top book is = ",book[-1])

book.pop()
print(book)
print("now the top book is = ",book[-1])

book.pop()
if not book:
    print("no book left")
