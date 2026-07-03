"""
JSON report writing utilities.

Handles serialization and writing of analysis reports to JSON files.
"""

import json
import logging
from pathlib import Path
from typing import Any, Dict


logger = logging.getLogger(__name__)


class JsonWriter:
    """
    Writes analysis reports to JSON files.
    
    Provides utilities for serializing and writing structured data
    to JSON format with proper formatting and error handling.
    """
    
    def __init__(self, output_dir: Path) -> None:
        """
        Initialize JSON writer with output directory.
        
        Args:
            output_dir: Path object for output directory
        """
        self.output_dir = output_dir
        self.logger = logging.getLogger(__name__)
        
        # Create output directory if it doesn't exist
        self.output_dir.mkdir(parents=True, exist_ok=True)
    
    def write_report(self, report_data: Dict[str, Any], filename: str) -> Path:
        """
        Write a report to JSON file.
        
        Args:
            report_data: Dictionary containing report data
            filename: Name of output file (with or without .json extension)
            
        Returns:
            Path to the written file
            
        Raises:
            IOError: If file writing fails
        """
        # Ensure .json extension
        if not filename.endswith('.json'):
            filename = f"{filename}.json"
        
        output_path = self.output_dir / filename
        
        try:
            with open(output_path, 'w', encoding='utf-8') as f:
                json.dump(report_data, f, indent=2, ensure_ascii=False)
            
            self.logger.info(f"Report written to {output_path}")
            return output_path
        
        except IOError as e:
            self.logger.error(f"Failed to write report to {output_path}: {e}")
            raise
    
    def write_report_from_dataclass(self, report_obj: Any, filename: str) -> Path:
        """
        Write a report from a dataclass object.
        
        Args:
            report_obj: Dataclass object with to_dict() method
            filename: Name of output file
            
        Returns:
            Path to the written file
        """
        # Convert dataclass to dict using to_dict() method
        if hasattr(report_obj, 'to_dict'):
            report_dict = report_obj.to_dict()
        else:
            raise ValueError(
                f"Object of type {type(report_obj)} must have a to_dict() method"
            )
        
        return self.write_report(report_dict, filename)
    
    @staticmethod
    def dict_to_json_string(data: Dict[str, Any], pretty: bool = True) -> str:
        """
        Convert dictionary to JSON string.
        
        Args:
            data: Dictionary to convert
            pretty: Whether to use pretty formatting
            
        Returns:
            JSON string
        """
        indent = 2 if pretty else None
        return json.dumps(data, indent=indent, ensure_ascii=False)
