"""
Central analyzer engine that orchestrates all analysis tasks.

Provides extensible architecture for adding new analyzers without
modifying existing code. Follows strategy pattern for analyzer composition.
"""

import logging
from pathlib import Path
from typing import List, Dict, Any

from analyzers.tech_stack_analyzer import TechStackAnalyzer
from models.report_models import TechStackReport


logger = logging.getLogger(__name__)


class AnalyzerEngine:
    """
    Orchestrates repository analysis using multiple analyzers.
    
    Provides a central coordination point for all analysis tasks.
    Can be easily extended by adding new analyzer classes without
    modifying existing code.
    
    Usage:
        engine = AnalyzerEngine(repo_path)
        reports = engine.analyze()
        # reports['tech_stack'] contains TechStackReport
    """
    
    def __init__(self, repo_path: Path) -> None:
        """
        Initialize the analyzer engine with a repository path.
        
        Args:
            repo_path: Path object pointing to the repository root
            
        Raises:
            ValueError: If repo_path doesn't exist or isn't a directory
        """
        if not repo_path.exists():
            raise ValueError(f"Repository path does not exist: {repo_path}")
        
        if not repo_path.is_dir():
            raise ValueError(f"Repository path is not a directory: {repo_path}")
        
        self.repo_path = repo_path
        self.logger = logging.getLogger(__name__)
        self.logger.info(f"AnalyzerEngine initialized for {repo_path}")
    
    def analyze(self) -> Dict[str, Any]:
        """
        Run all configured analyzers on the repository.
        
        Returns:
            Dictionary containing reports from all analyzers:
            {
                'tech_stack': TechStackReport,
                # Future analyzers can be added here
                # 'folder_structure': FolderAnalysisReport,
                # 'complexity': ComplexityReport,
                # etc.
            }
        """
        reports = {}
        
        self.logger.info("Starting analysis pipeline")
        
        # Tech Stack Analysis
        self.logger.debug("Running TechStackAnalyzer")
        tech_stack_analyzer = TechStackAnalyzer(self.repo_path)
        reports['tech_stack'] = tech_stack_analyzer.analyze()
        
        # Future analyzers can be added here following the same pattern:
        # 
        # # Folder Structure Analysis
        # folder_analyzer = FolderAnalyzer(self.repo_path)
        # reports['folder_structure'] = folder_analyzer.analyze()
        #
        # # Complexity Analysis
        # complexity_analyzer = ComplexityAnalyzer(self.repo_path)
        # reports['complexity'] = complexity_analyzer.analyze()
        #
        # etc.
        
        self.logger.info("Analysis pipeline complete")
        
        return reports
    
    def get_tech_stack_report(self) -> TechStackReport:
        """
        Run tech stack analysis and return the report.
        
        Returns:
            TechStackReport object
        """
        analyzer = TechStackAnalyzer(self.repo_path)
        return analyzer.analyze()
    
    # Extension point for future analyzers
    # Add new methods following this pattern:
    #
    # def get_folder_structure_report(self) -> FolderAnalysisReport:
    #     """Run folder structure analysis."""
    #     analyzer = FolderAnalyzer(self.repo_path)
    #     return analyzer.analyze()
    #
    # def get_complexity_report(self) -> ComplexityReport:
    #     """Run complexity analysis."""
    #     analyzer = ComplexityAnalyzer(self.repo_path)
    #     return analyzer.analyze()
