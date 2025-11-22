from pymongo import MongoClient
from bson.objectid import ObjectId

# Connessione al database MongoDB
client = MongoClient("mongodb://localhost:27017/")  # Assicurati di usare l'host corretto se necessario
db = client["bookstore"]  # Nome del database
publishers_collection = db["publishers"]
books_collection = db["books"]

# Dati degli editori
publishers = [
    {"name": "Einaudi", "founded_year": 1933, "country": "Italia"},
    {"name": "Penguin Random House", "founded_year": 2013, "country": "USA"},
    {"name": "Mondadori", "founded_year": 1907, "country": "Italia"},
    {"name": "HarperCollins", "founded_year": 1989, "country": "USA"},
    {"name": "Feltrinelli", "founded_year": 1954, "country": "Italia"}
]

# Inserimento degli editori nel database
publisher_ids = {}
for publisher in publishers:
    result = publishers_collection.insert_one(publisher)
    publisher_ids[publisher["name"]] = result.inserted_id  # Salvo l'ID per il riferimento futuro

# Dati dei libri
books = [
    {"title": "Il barone rampante", "author": "Italo Calvino", "genre": "Romanzo", "year": 1957, "publisher_id": publisher_ids["Einaudi"]},
    {"title": "Se una notte d'inverno un viaggiatore", "author": "Italo Calvino", "genre": "Romanzo", "year": 1979, "publisher_id": publisher_ids["Einaudi"]},
    {"title": "Il nome della rosa", "author": "Umberto Eco", "genre": "Giallo", "year": 1980, "publisher_id": publisher_ids["Einaudi"]},
    {"title": "Il codice da Vinci", "author": "Dan Brown", "genre": "Giallo", "year": 2003, "publisher_id": publisher_ids["Penguin Random House"]},
    {"title": "Harry Potter e la pietra filosofale", "author": "J.K. Rowling", "genre": "Fantasy", "year": 1997, "publisher_id": publisher_ids["Penguin Random House"]},
    {"title": "Il signore degli anelli", "author": "J.R.R. Tolkien", "genre": "Fantasy", "year": 1954, "publisher_id": publisher_ids["Penguin Random House"]},
    {"title": "1984", "author": "George Orwell", "genre": "Romanzo", "year": 1949, "publisher_id": publisher_ids["Mondadori"]},
    {"title": "Hunger Games", "author": "Suzanne Collins", "genre": "Fantasy", "year": 2008, "publisher_id": publisher_ids["Mondadori"]},
    {"title": "La ragazza del treno", "author": "Paula Hawkins", "genre": "Giallo", "year": 2015, "publisher_id": publisher_ids["Mondadori"]},
    {"title": "Harry Potter e il prigioniero di Azkaban", "author": "J.K. Rowling", "genre": "Fantasy", "year": 1999, "publisher_id": publisher_ids["HarperCollins"]},
    {"title": "Il piccolo principe", "author": "Antoine de Saint-Exupéry", "genre": "Romanzo", "year": 1943, "publisher_id": publisher_ids["HarperCollins"]},
    {"title": "Il vecchio e il mare", "author": "Ernest Hemingway", "genre": "Romanzo", "year": 1952, "publisher_id": publisher_ids["HarperCollins"]},
    {"title": "Sostiene Pereira", "author": "Antonio Tabucchi", "genre": "Romanzo", "year": 1994, "publisher_id": publisher_ids["Feltrinelli"]},
    {"title": "La ragazza del treno", "author": "Paula Hawkins", "genre": "Giallo", "year": 2015, "publisher_id": publisher_ids["Feltrinelli"]},
    {"title": "Cecità", "author": "José Saramago", "genre": "Romanzo", "year": 1995, "publisher_id": publisher_ids["Feltrinelli"]}
]

# Inserimento dei libri nel database
for book in books:
    books_collection.insert_one(book)

print("Dati inseriti con successo!")
