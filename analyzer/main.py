"""
Command-line interface and main entry point for repository analyzer.

Accepts repository path as argument and generates analysis reports.
"""

import argparse
import logging
import sys
from pathlib import Path

from analyzer.analyzer_engine import AnalyzerEngine
from utils.mongo_writer import MongoWriter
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
  python analyzer/main.py -r /path/to/repo -m mongodb://localhost:27017/
        """
    )
    
    parser.add_argument(
        '--repo-path', '-r',
        required=True,
        type=str,
        help='Path to the local repository to analyze (required)'
    )
    
    parser.add_argument(
        '--mongodb-uri', '-m',
        type=str,
        default='mongodb://localhost:27017/',
        help='MongoDB connection URI (default: mongodb://localhost:27017/)'
    )
    
    parser.add_argument(
        '--json-out', '-j',
        type=str,
        default='',
        help='Optional path to write JSON report output (disables MongoDB storage)'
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
        
        logger.info(f"Repository path: {repo_path}")
        logger.info(f"MongoDB URI: {args.mongodb_uri}")
        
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
        
        # Write report to MongoDB or JSON file
        if 'tech_stack' in reports:
            tech_stack_report = reports['tech_stack']
            report_dict = tech_stack_report.to_dict()
            
            if args.json_out:
                # Direct JSON file output (no MongoDB)
                json_path = Path(args.json_out).resolve()
                writer = JsonWriter(json_path.parent)
                writer.write_report(report_dict, json_path.name)
                logger.info(f"Tech stack report written to file successfully: {json_path}")
                print(f"\n[SUCCESS] Analysis complete. Report successfully saved to file: {json_path}")
            else:
                # Store in MongoDB, with graceful fallback to file on failure
                try:
                    writer = MongoWriter(uri=args.mongodb_uri)
                    writer.write_report(report_dict)
                    logger.info("Tech stack report written to MongoDB successfully")
                    print("\n[SUCCESS] Analysis complete. Report successfully saved to MongoDB database 'repository_analyzer', collection 'repository_reports'.")
                except Exception as db_err:
                    fallback_dir = Path('./reports')
                    logger.warning(f"MongoDB write failed: {db_err}. Falling back to local JSON output.")
                    writer = JsonWriter(fallback_dir)
                    fallback_path = writer.write_report(report_dict, 'tech-stack.json')
                    print(f"\n[SUCCESS] Analysis complete. MongoDB write failed. Report fallback saved to file: {fallback_path}")
        
        # Future reports (e.g. folder structure, complexity) are skipped to write only tech stacks
        
        logger.info("Analysis complete")
        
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
