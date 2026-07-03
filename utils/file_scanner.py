"""
File scanning utilities for repository analysis.

Provides functionality to recursively scan repository directories
and collect files for analysis.
"""

import logging
from pathlib import Path
from typing import List, Set
from utils.constants import EXCLUDED_DIRS, EXCLUDED_FILES


logger = logging.getLogger(__name__)


class FileScanner:
    """
    Recursively scans repository directories to collect files.
    
    Excludes common directories and files that don't need analysis
    (node_modules, __pycache__, .git, etc.).
    """
    
    def __init__(self, repo_path: Path) -> None:
        """
        Initialize scanner with repository path.
        
        Args:
            repo_path: Path object pointing to the repository root
        """
        self.repo_path = repo_path
        self.logger = logging.getLogger(__name__)
    
    def scan_files(self) -> List[Path]:
        """
        Recursively scan repository and return all relevant files.
        
        Returns:
            List of Path objects for all analyzed files
        """
        files: List[Path] = []
        
        try:
            for item in self.repo_path.rglob('*'):
                if self._should_include_item(item):
                    if item.is_file():
                        files.append(item)
        except PermissionError as e:
            self.logger.warning(f"Permission denied while scanning: {e}")
        
        return files
    
    def _should_include_item(self, item: Path) -> bool:
        """
        Check if an item should be included in analysis.
        
        Args:
            item: Path object to check
            
        Returns:
            True if item should be included, False otherwise
        """
        # Check parent paths for excluded directories (applies to both files and subdirectories)
        for part in item.parts:
            if part in EXCLUDED_DIRS:
                return False

        # Check if directory should be excluded
        if item.is_dir():
            if item.name in EXCLUDED_DIRS:
                return False
        
        # Check if file should be excluded
        if item.is_file():
            if item.name in EXCLUDED_FILES:
                return False
            if item.suffix in ['.pyc', '.pyo', '.pyd']:
                return False
        
        return True
    
    def scan_config_files(self) -> Set[str]:
        """
        Scan repository for important configuration files.
        
        Returns:
            Set of configuration file names and directory paths found
        """
        config_files: Set[str] = set()
        
        try:
            # First, check for top-level config files and directories
            for item in self.repo_path.iterdir():
                if item.is_file():
                    config_files.add(item.name)
                elif item.is_dir():
                    # Add directory name for detection (even excluded ones)
                    config_files.add(item.name)
                    
                    # Recursively check nested directories (but not excluded ones)
                    if item.name not in EXCLUDED_DIRS:
                        for nested_item in item.rglob('*'):
                            if nested_item.is_file():
                                config_files.add(nested_item.name)
                            elif nested_item.is_dir():
                                try:
                                    rel_path = nested_item.relative_to(self.repo_path)
                                    config_files.add(str(rel_path).replace('\\', '/'))
                                except ValueError:
                                    pass
        except PermissionError as e:
            self.logger.warning(f"Permission denied while scanning config files: {e}")
        
        return config_files
    
    def read_file_content(self, file_path: Path) -> str:
        """
        Read file content with error handling.
        
        Args:
            file_path: Path to file to read
            
        Returns:
            File content as string, or empty string if read fails
        """
        try:
            # Try UTF-8 first
            return file_path.read_text(encoding='utf-8')
        except UnicodeDecodeError:
            try:
                # Fallback to latin-1
                return file_path.read_text(encoding='latin-1')
            except Exception as e:
                self.logger.debug(f"Could not read file {file_path}: {e}")
                return ""
        except Exception as e:
            self.logger.debug(f"Error reading file {file_path}: {e}")
            return ""
