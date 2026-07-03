"""
Command-line interface and main entry point for repository analyzer.

Accepts repository path as argument and generates analysis reports.
"""

import argparse
import logging
import sys
from pathlib import Path

from analyzer.analyzer_engine import AnalyzerEngine
from utils.json_writer import JsonWriter


def setup_logging(verbose: bool = False) -> None:
    """
    Configure logging for the application.
    
    Args:
        verbose: Enable verbose logging if True
    """
    level = logging.DEBUG if verbose else logging.INFO
    logging.basicConfig(
        level=level,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )


def parse_arguments() -> argparse.Namespace:
    """
    Parse command-line arguments.
    
    Returns:
        Parsed arguments namespace
    """
    parser = argparse.ArgumentParser(
        description='Analyze a repository and generate technology stack report',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python analyzer/main.py --repo-path ../employee-management-portal
  python analyzer/main.py --repo-path ./workspace/project --verbose
  python analyzer/main.py -r /path/to/repo -o ./my-reports
        """
    )
    
    parser.add_argument(
        '--repo-path', '-r',
        required=True,
        type=str,
        help='Path to the local repository to analyze (required)'
    )
    
    parser.add_argument(
        '--output-dir', '-o',
        type=str,
        default='./reports',
        help='Output directory for reports (default: ./reports)'
    )
    
    parser.add_argument(
        '--verbose', '-v',
        action='store_true',
        help='Enable verbose logging'
    )
    
    return parser.parse_args()


def main() -> int:
    """
    Main entry point for the analyzer.
    
    Returns:
        Exit code (0 for success, 1 for failure)
    """
    try:
        # Parse arguments
        args = parse_arguments()
        
        # Setup logging
        setup_logging(verbose=args.verbose)
        logger = logging.getLogger(__name__)
        
        logger.info("Repository Analyzer started")
        
        # Convert paths
        repo_path = Path(args.repo_path).resolve()
        output_dir = Path(args.output_dir)
        
        logger.info(f"Repository path: {repo_path}")
        logger.info(f"Output directory: {output_dir}")
        
        # Validate repository path
        if not repo_path.exists():
            logger.error(f"Repository path does not exist: {repo_path}")
            return 1
        
        if not repo_path.is_dir():
            logger.error(f"Repository path is not a directory: {repo_path}")
            return 1
        
        # Initialize analyzer engine
        engine = AnalyzerEngine(repo_path)
        
        # Run analysis
        reports = engine.analyze()
        
        # Write reports
        writer = JsonWriter(output_dir)
        
        # Write tech stack report
        if 'tech_stack' in reports:
            tech_stack_report = reports['tech_stack']
            output_path = writer.write_report_from_dataclass(
                tech_stack_report,
                'tech-stack.json'
            )
            logger.info(f"Tech stack report written to {output_path}")
        
        # Future reports can be written here:
        # if 'folder_structure' in reports:
        #     writer.write_report_from_dataclass(reports['folder_structure'], 'folder-structure.json')
        # if 'complexity' in reports:
        #     writer.write_report_from_dataclass(reports['complexity'], 'complexity.json')
        
        logger.info("Analysis complete")
        print(f"\n[SUCCESS] Analysis complete. Reports written to {output_dir}")
        
        return 0
    
    except KeyboardInterrupt:
        logger.info("Analysis interrupted by user")
        print("\n[INFO] Analysis interrupted.")
        return 130
    
    except Exception as e:
        logger = logging.getLogger(__name__)
        logger.error(f"Analysis failed: {e}", exc_info=True)
        print(f"\n[ERROR] Analysis failed: {e}")
        return 1


if __name__ == '__main__':
    sys.exit(main())
