"""
Technology stack analyzer.

Detects programming languages, frameworks, and tools used in a repository.
"""

import logging
from pathlib import Path
from typing import Set

from models.report_models import TechStackReport
from utils.file_scanner import FileScanner
from utils.constants import (
    LANGUAGE_EXTENSIONS,
    CONFIG_FILE_DETECTION,
    FRAMEWORK_PATTERNS,
    BACKEND_TECHNOLOGIES,
    FRONTEND_TECHNOLOGIES,
    TESTING_TOOLS,
    DATABASE_TECHNOLOGIES,
    DEVOPS_TOOLS,
    PACKAGE_MANAGERS,
    VERSION_CONTROL,
)


logger = logging.getLogger(__name__)


class TechStackAnalyzer:
    """
    Analyzes a repository to detect the technology stack.
    
    Scans files and configuration to identify:
    - Programming languages
    - Frameworks and libraries
    - Backend technologies
    - Frontend technologies
    - Testing tools
    - Database systems
    - DevOps and CI/CD tools
    - Package managers
    - Version control systems
    """
    
    def __init__(self, repo_path: Path) -> None:
        """
        Initialize the analyzer with a repository path.
        
        Args:
            repo_path: Path object pointing to the repository root
        """
        self.repo_path = repo_path
        self.scanner = FileScanner(repo_path)
        self.logger = logging.getLogger(__name__)
    
    def analyze(self) -> TechStackReport:
        """
        Perform technology stack analysis on the repository.
        
        Returns:
            TechStackReport containing detected technologies
        """
        repo_name = self.repo_path.name
        report = TechStackReport(repository=repo_name)
        
        self.logger.info(f"Starting analysis of {repo_name}")
        
        # Scan files
        files = self.scanner.scan_files()
        config_files = self.scanner.scan_config_files()
        
        self.logger.info(f"Found {len(files)} files to analyze")
        
        # Analyze files for languages
        self._detect_languages(files, report)
        
        # Detect configuration-based technologies
        self._detect_from_config_files(config_files, report)
        
        # Detect framework-based technologies
        self._detect_frameworks(files, report)
        
        # Detect testing tools
        self._detect_testing_tools(config_files, report)
        
        # Detect databases
        self._detect_databases(files, config_files, report)
        
        # Detect DevOps tools
        self._detect_devops_tools(config_files, report)
        
        # Detect version control
        self._detect_version_control(config_files, report)
        
        # Categorize technologies
        self._categorize_technologies(report)
        
        self.logger.info(f"Analysis complete for {repo_name}")
        
        return report
    
    def _detect_languages(self, files: list, report: TechStackReport) -> None:
        """Detect programming languages from file extensions."""
        detected_languages: Set[str] = set()
        
        for file_path in files:
            ext = file_path.suffix.lower()
            if ext in LANGUAGE_EXTENSIONS:
                detected_languages.add(LANGUAGE_EXTENSIONS[ext])
        
        for lang in detected_languages:
            report.add_language(lang)
    
    def _detect_from_config_files(
        self, config_files: set, report: TechStackReport
    ) -> None:
        """Detect technologies from known configuration files."""
        for config_file in config_files:
            if config_file in CONFIG_FILE_DETECTION:
                techs = CONFIG_FILE_DETECTION[config_file]
                for tech in techs:
                    if tech in BACKEND_TECHNOLOGIES:
                        report.add_backend(tech)
                    elif tech in FRONTEND_TECHNOLOGIES:
                        report.add_frontend(tech)
                    else:
                        # Generic detection
                        if 'npm' in tech or 'yarn' in tech or 'pnpm' in tech:
                            report.add_package_manager(tech)
                        elif tech in ['Docker', 'Kubernetes', 'GitHub Actions']:
                            report.add_devops(tech)
                        elif tech == 'Git':
                            report.add_version_control(tech)
            
            # Special handling for directories and paths
            if '.github' in config_file and 'workflows' in config_file:
                report.add_devops('GitHub Actions')
            elif '.github' in config_file:
                report.add_devops('GitHub Actions')
            elif '.gitlab-ci' in config_file:
                report.add_devops('GitLab CI')
            elif '.circleci' in config_file:
                report.add_devops('CircleCI')
    
    def _detect_frameworks(self, files: list, report: TechStackReport) -> None:
        """Detect frameworks from file content and package.json."""
        content_cache = {}
        
        for file_path in files:
            # Cache package.json for framework detection
            if file_path.name == 'package.json':
                content = self.scanner.read_file_content(file_path)
                content_cache['package.json'] = content
            
            # Cache requirements.txt
            if file_path.name == 'requirements.txt':
                content = self.scanner.read_file_content(file_path)
                content_cache['requirements.txt'] = content
        
        # Detect frameworks from cached content
        for framework, patterns in FRAMEWORK_PATTERNS.items():
            # Check imports in files
            for file_path in files:
                if file_path.suffix in ['.js', '.ts', '.jsx', '.tsx', '.py']:
                    content = self.scanner.read_file_content(file_path)
                    for import_pattern in patterns.get('imports', []):
                        if import_pattern.lower() in content.lower():
                            report.add_framework(framework)
                            break
            
            # Check package.json
            if 'package.json' in content_cache:
                content = content_cache['package.json']
                if framework.lower() in content.lower():
                    report.add_framework(framework)
            
            # Check requirements.txt
            if 'requirements.txt' in content_cache:
                content = content_cache['requirements.txt']
                for keyword in patterns.get('keywords', []):
                    if keyword.lower() in content.lower():
                        report.add_framework(framework)
                        break
    
    def _detect_testing_tools(
        self, config_files: set, report: TechStackReport
    ) -> None:
        """Detect testing frameworks and tools."""
        for testing_tool, patterns in TESTING_TOOLS.items():
            for pattern in patterns:
                # Check for exact match or substring match
                for config_file in config_files:
                    if pattern in config_file or pattern.lower() in config_file.lower():
                        report.add_testing(testing_tool)
                        break
    
    def _detect_databases(
        self, files: list, config_files: set, report: TechStackReport
    ) -> None:
        """Detect database technologies."""
        # Only check in configuration and package files
        relevant_files = {'package.json', 'requirements.txt', 'setup.py', 'pyproject.toml', 'Gemfile', 'composer.json', 'go.mod', 'Cargo.toml', 'pom.xml', 'build.gradle'}
        
        for file_path in files:
            if file_path.name in relevant_files:
                content = self.scanner.read_file_content(file_path)
                
                for db_name, patterns in DATABASE_TECHNOLOGIES.items():
                    for pattern in patterns:
                        if pattern.lower() in content.lower():
                            report.add_database(db_name)
                            break
    
    def _detect_devops_tools(
        self, config_files: set, report: TechStackReport
    ) -> None:
        """Detect DevOps and CI/CD tools."""
        for devops_tool, patterns in DEVOPS_TOOLS.items():
            for pattern in patterns:
                if pattern.lower() in [cf.lower() for cf in config_files]:
                    report.add_devops(devops_tool)
                    break
    
    def _detect_version_control(
        self, config_files: set, report: TechStackReport
    ) -> None:
        """Detect version control systems."""
        for vcs, patterns in VERSION_CONTROL.items():
            for pattern in patterns:
                # Check directly in config files
                if pattern in config_files:
                    report.add_version_control(vcs)
                    break
                # Also check for the pattern in any config file path
                for config_file in config_files:
                    if pattern in config_file:
                        report.add_version_control(vcs)
                        break
    
    def _categorize_technologies(self, report: TechStackReport) -> None:
        """
        Categorize detected technologies into frontend/backend if not already done.
        """
        # Auto-categorize based on known technology categories
        all_detected = (
            set(report.languages)
            | set(report.frameworks)
            | set(report.package_managers)
        )
        
        for tech in all_detected:
            if tech in FRONTEND_TECHNOLOGIES and tech not in report.frontend:
                report.add_frontend(tech)
            elif tech in BACKEND_TECHNOLOGIES and tech not in report.backend:
                report.add_backend(tech)
