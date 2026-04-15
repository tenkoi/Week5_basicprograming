#task - create one book using a dictionary 1.Title 2.genre 3. Year 4. rating
# Then create list with 3 books

#one book store as dictionary

book1 = {
    "title": "The Hobbit",
    "Genre" : " fantasy",
    "Year" : 1937 ,
    "Rating": 8.8
}
# A lis of dictionaries to store multiple books
books = [
    {"title": "The Hobbits", "genre": "Fantasy", "year": "1937", "rating": 8.8},
    {"title": "Atomic Habbits" , "genre": "Self-Help", "year": 2018, "rating": 8.5},
    { "title": "Dune", "genre" : "Sci-Fi", "year": 1965, "rating": 9.0}
     
]
# loop through the list and print each title
for book in books:
    print(book["title"])

# This function add one new books into the book list
def add_book(books):
    title = input("Enter book title:")
    genre = input(" Enter genre:")
    year = int(input("Enter year: "))
    rating = float(input("Enter rating:"))

    # create a dictionary for new book
    book = {
        "title": title,
        "genre": genre,
        "year" : year,
        "rating" : rating
    }

    # Add new dictionary into the list
    books.append(book)
    print("Book added successfully")

 #example
books = []
add_book(books)
print(books)