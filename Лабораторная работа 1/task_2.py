# TODO Найдите количество книг, которое можно разместить на дискете
page = 100
line = 50
symbol = 25
size_of_symbol = 4
numbers_of_symbol = symbol * line * page
megabite = ( numbers_of_symbol * size_of_symbol ) / 1024 ** 2
books = 1.44 // megabite

print("Количество книг, помещающихся на дискету:", int(books))
