# Example Python Code to Insert a Document
import pymongo
from pymongo import MongoClient
from bson.objectid import ObjectId


class AnimalShelter(object):
    """Handles CRUD operations for the Animal collection in MongoDB."""

    def __init__(self, username, password):
        """Initialize a MongoDB connection to the 'aac' database and 'animals' collection.

        Uses predefined connection variables for user authentication and connection.
        Raises an exception if the connection fails.

        Raises:
            Exception: If the connection to MongoDB fails.
        """
        try:
            # Connection variables
            USER = username
            PASS = password
            HOST = 'localhost'
            PORT = 27017
            DB = 'aac'
            COL = 'animals'

            # Establish MongoDB connection
            self.client = MongoClient('mongodb://%s:%s@%s:%d/?authSource=admin' % (USER, PASS, HOST, PORT))
            self.database = self.client['%s' % (DB)]
            self.collection = self.database['%s' % (COL)]

        except Exception as e:
            raise Exception(f'Error with instantiation: {e}') from e

    # A method to return the next available record number for use in the create method
    def next_record_num(self):
        """Retrieve the next available record number for creating new documents.

        Queries the database to find the highest record number and increments it by 1.
        If no records exist, raises an exception.

        Returns:
            int: The next available record number.

        Raises:
            Exception: If no data exists in the database or a database error occurs.
        """
        try:
            # Find the document with the highest rec_num
            last_record = self.collection.find().sort("rec_num", pymongo.DESCENDING).limit(1)
            last_record_list = list(last_record)
            # if the document exist
            if last_record_list:
                # Return the next record number
                return int(last_record_list[0].get('rec_num')) + 1

            else:
                raise Exception("No data in database")

        except Exception as e:
            raise Exception(f'Error in next_record_num: {e}') from e

    def create(self, data: dict[str, any] | list[dict[str, any]]) -> bool:
        """Create one or more documents in the Animal collection.

        Args:
            data: A dictionary or list of dictionaries containing document data.
                  Each dictionary must have string keys and values of any type.

        Returns:
            bool: True if the insertion was acknowledged by MongoDB, False otherwise.

        Raises:
            ValueError: If the input data is empty.
            Exception: If a database error occurs during insertion.
        """
        if not data:
            raise ValueError("Empty argument for create function")

        try:
            # Get the next available record number
            record_num = self.next_record_num()
            if isinstance(data, list):
                # Add record numbers to each document in the list
                for animal in data:
                    animal['rec_num'] = record_num
                    record_num += 1

                # Insert multiple documents
                result = self.collection.insert_many(data)

            # else data is dictionary
            else:
                # Add record number to single document
                data['rec_num'] = record_num
                # Insert single document
                result = self.collection.insert_one(data)  # data is a single dictionary

            # return the acknowledged property of insertion result
            return result.acknowledged

        except Exception as e:
            raise Exception(f'Error writing to database: {e}') from e
                        
    # Function to help with pagination
    def count(self, query):
        """Counts documents matching read query."""
        try:
            return self.collection.count_documents(query)
        except Exception as e:
            raise Exception(f'Error counting documents: {e}') from e

    # Implement the R in CRUD.
    def read(self, query: dict[str, any], skip: int = 0, 
             limit: int = None, 
             sort: dict[str, any] = None) -> list:
        """Retrieve documents from the Animal collection based on a query.

        Args:
            query: A dictionary specifying the query filter.
            skip: Number of documents to skip (default: 0).
            limit: Maximum number of documents to return (default: None, no limit).
            sort: Dictionary specifying sort order (default: None, no sorting).

        Returns:
            list: A list of matching documents. Returns an empty list if no matches are found.

        Raises:
            Exception: If a database error occurs during the query.
        """

        try:
            # get cursor from database
            cursor = self.collection.find(query)
            # Modify read results for pagination
            if skip:
                cursor = cursor.skip(skip)
            if sort:
                cursor = cursor.sort(sort)
            if limit:
                cursor = cursor.limit(limit)
                
            # Execute query and return results as a list
            return list(cursor)

        except Exception as e:
            raise Exception(f'Error when searching database: {e}') from e

    def update(self, update_filter: dict[str, any],
               update_data: list[dict[str, dict[str, any]]] |
                            dict[str, dict[str, any]]) -> int:
        """Update documents in the Animal collection based on a filter.

        Args:
            update_filter: A dictionary specifying the filter to select documents.
            update_data: A dictionary or list of dictionaries containing update operations
                         (e.g., {"$set": {"field1": value1}}).

        Returns:
            int: The number of documents modified.

        Raises:
            ValueError: If either update_filter or update_data is empty.
            Exception: If a database error occurs during the update.
        """
        # validate arguments
        if not update_filter or not update_data:
            raise ValueError("One or more arguments empty in update function")

        try:
            # Perform update operation (supports both single and multiple updates)
            update_results = self.collection.update_many(update_filter, update_data)

            return update_results.modified_count

        except Exception as e:  # catch database errors
            raise Exception(f'Error updating database: {e}') from e

    def delete(self, delete_filter: dict[str, any]) -> int:
        """Delete documents from the Animal collection based on a filter.

        Args:
            delete_filter: A dictionary specifying the filter to select documents for deletion.

        Returns:
            int: The number of documents deleted.

        Raises:
            ValueError: If the delete_filter is empty.
            Exception: If a database error occurs during deletion.
        """
        # Check argument for empty values
        if not delete_filter:
            raise ValueError("Empty delete filter argument")

        try:
            # Delete documents matching the filter
            delete_result = self.collection.delete_many(delete_filter)

            return delete_result.deleted_count

        except Exception as e:
            raise Exception(f'Error deleting records: {e}') from e
            
    def distinct(self, field: str = '', query: dict[str, any] = {}) -> list:
        if not field:
            return []
        
        return self.collection.distinct(field, query)
    
    def count(self, query: dict[str, any] = {}) -> int:
        return self.collection.count_documents(query)
        