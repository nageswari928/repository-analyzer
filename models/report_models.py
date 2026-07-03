"""
Data models for repository analysis reports.

Uses dataclasses for type safety and structured data representation.
"""

from dataclasses import dataclass, field, asdict
from datetime import datetime
from typing import List


@dataclass
class TechStackReport:
    """
    Report model for technology stack analysis.
    
    Attributes:
        repository: Repository name/path
        analysis_timestamp: ISO format timestamp of analysis
        languages: Detected programming languages
        frameworks: Detected frameworks
        backend: Backend technologies
        frontend: Frontend technologies
        testing: Testing frameworks
        database: Database technologies
        devops: DevOps/Infrastructure tools
        package_managers: Package managers detected
        version_control: Version control systems
    """
    
    repository: str
    analysis_timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat())
    languages: List[str] = field(default_factory=list)
    frameworks: List[str] = field(default_factory=list)
    backend: List[str] = field(default_factory=list)
    frontend: List[str] = field(default_factory=list)
    testing: List[str] = field(default_factory=list)
    database: List[str] = field(default_factory=list)
    devops: List[str] = field(default_factory=list)
    package_managers: List[str] = field(default_factory=list)
    version_control: List[str] = field(default_factory=list)
    
    def to_dict(self) -> dict:
        """Convert report to dictionary for JSON serialization."""
        return asdict(self)
    
    def add_language(self, language: str) -> None:
        """Add a language if not already present."""
        if language not in self.languages:
            self.languages.append(language)
    
    def add_framework(self, framework: str) -> None:
        """Add a framework if not already present."""
        if framework not in self.frameworks:
            self.frameworks.append(framework)
    
    def add_backend(self, tech: str) -> None:
        """Add a backend technology if not already present."""
        if tech not in self.backend:
            self.backend.append(tech)
    
    def add_frontend(self, tech: str) -> None:
        """Add a frontend technology if not already present."""
        if tech not in self.frontend:
            self.frontend.append(tech)
    
    def add_testing(self, tool: str) -> None:
        """Add a testing tool if not already present."""
        if tool not in self.testing:
            self.testing.append(tool)
    
    def add_database(self, db: str) -> None:
        """Add a database technology if not already present."""
        if db not in self.database:
            self.database.append(db)
    
    def add_devops(self, tool: str) -> None:
        """Add a DevOps tool if not already present."""
        if tool not in self.devops:
            self.devops.append(tool)
    
    def add_package_manager(self, manager: str) -> None:
        """Add a package manager if not already present."""
        if manager not in self.package_managers:
            self.package_managers.append(manager)
    
    def add_version_control(self, vcs: str) -> None:
        """Add a version control system if not already present."""
        if vcs not in self.version_control:
            self.version_control.append(vcs)
