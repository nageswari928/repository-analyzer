"""
MongoDB report writing utilities.

Handles connection and writing of analysis reports to MongoDB database.
"""

import logging
from typing import Any, Dict
from pymongo import MongoClient


logger = logging.getLogger(__name__)


class MongoWriter:
    """
    Writes analysis reports to MongoDB.
    
    Provides utility functions to connect to a MongoDB database
    and store/update repository reports.
    """
    
    def __init__(
        self,
        uri: str = "mongodb://localhost:27017/",
        db_name: str = "repository_analyzer",
        collection_name: str = "repository_reports"
    ) -> None:
        """
        Initialize MongoDB writer.
        
        Args:
            uri: MongoDB connection URI
            db_name: Database name
            collection_name: Collection name
        """
        self.uri = uri
        self.db_name = db_name
        self.collection_name = collection_name
        self.logger = logging.getLogger(__name__)
        
    def write_report(self, report_data: Dict[str, Any]) -> None:
        """
        Write a report to MongoDB. Updates existing record if repository name matches.
        
        Args:
            report_data: Dictionary containing report details
            
        Raises:
            Exception: If database connection or writing fails
        """
        repo_name = report_data.get("repository", "unknown")
        
        try:
            self.logger.info(f"Connecting to MongoDB at {self.uri}")
            # Initialize client with a timeout of 5 seconds
            client = MongoClient(self.uri, serverSelectionTimeoutMS=5000)
            
            # Ping database to verify connection
            client.admin.command('ping')
            
            db = client[self.db_name]
            collection = db[self.collection_name]
            
            self.logger.info(
                f"Saving tech stack report for '{repo_name}' in MongoDB "
                f"('{self.db_name}.{self.collection_name}')"
            )
            
            # Upsert the report using repository name as query key
            result = collection.update_one(
                {"repository": repo_name},
                {"$set": report_data},
                upsert=True
            )
            
            if result.matched_count > 0:
                self.logger.info(f"Updated existing tech stack report for '{repo_name}'")
            else:
                self.logger.info(f"Inserted new tech stack report for '{repo_name}'")
                
            client.close()
            
        except Exception as e:
            self.logger.error(f"Failed to write report for '{repo_name}' to MongoDB: {e}")
            raise
