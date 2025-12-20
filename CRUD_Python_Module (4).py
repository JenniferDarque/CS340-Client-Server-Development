from pymongo import MongoClient, errors
from bson.objectid import ObjectId

class AnimalShelter(object):
    """ CRUD operations for Animal collection in MongoDB """

    def __init__(self):
        # Initializing the MongoClient. This helps to access the MongoDB 
        # databases and collections. This is hard-wired to use the aac 
        # database, the animals collection, and the aac user. 
        # 
        # You must edit the password below for your environment. 

        # Connection Variables 
        USER = 'aacuser'
        PASS = 'Gremlin1'
        HOST = 'localhost'
        PORT = 27017
        DB = 'aac'
        COL = 'animals'
        
        # Initialize Connection
        try:
            self.client = MongoClient(f'mongodb://{USER}:{PASS}@{HOST}:{PORT}')
            self.database = self.client[DB]
            self.collection = self.database[COL]
            print("Connected successfully to MongoDB")
        except errors.ConnectionFailure as e:
            # Handle connection errors
            print(f"Could not connect to MongoDB: {e}")

    def create(self, data):
        # Method to insert a new document into the collection
        if data is not None:
            try:
                # Add data into the collection
                self.collection.insert_one(data)
                return True  # Return True if insertion is successful
            except errors.PyMongoError as e:
                # Handle errors that occur in add
                print(f"An error occurred while inserting data: {e}")
                return False  # Return False if there is an error 
        else:
            # Raise an Exception if the data parameter is empty
            raise Exception("Nothing to save, because data parameter is empty!")

    def read(self, query):
        # Method to read documents from the collection
        if query is not None:
            try:
                # Find documents that match the query
                results = list(self.collection.find(query))
                return results  # Return the list of documents
            except errors.PyMongoError as e:
                # Handle errors from with the read operation
                print(f"An error occurred while reading data: {e}")
                return []  # Return an empty list if an error occurs
        else:
            # Raise an Exception if the query parameter is empty
            raise Exception("Query parameter is empty")
     
    def update(self, query, new_values):
        if query is not None and new_values is not None:
            try:
                result = self.collection.update_many(query, {'$set': new_values})
                return result.modified_count
            except errors.PyMongoError as e:
                print(f"An error occurred while updating data: {e}")
                return 0
        else:
            raise ValueError("Query or new_values parameter is empty")

    def delete(self, query):
        if query is not None:
            try:
                result = self.collection.delete_many(query)
                return result.deleted_count
            except errors.PyMongoError as e:
                print(f"An error occurred while deleting data: {e}")
                return 0
        else:
            raise ValueError("Query parameter is empty")