# Repository Analyzer

A production-ready Python analyzer for scanning local repositories and generating technology stack reports in JSON format.

## Purpose

This tool analyzes an **already available** local repository directory and generates detailed reports about the technology stack used. It is NOT a web application and has NO network dependencies.

### What It Does
- ✅ Analyzes local repository directories
- ✅ Detects programming languages, frameworks, and tools
- ✅ Generates structured JSON reports
- ✅ Extensible architecture for future analyzers

### What It Does NOT Do
- ❌ Clone repositories (repository must already be local)
- ❌ Access GitHub APIs
- ❌ Trigger CI/CD pipelines
- ❌ Provide web interface
- ❌ Use any web framework

## Requirements

- Python 3.11+
- No external dependencies (uses only Python standard library)

## Installation

1. Clone or download this project
2. Navigate to the project directory
3. No installation needed - uses only standard library

## Usage

### Basic Usage

```bash
python analyzer/main.py --repo-path /path/to/repository
```

### With Custom Output Directory

```bash
python analyzer/main.py --repo-path /path/to/repository --output-dir ./my-reports
```

### Verbose Mode

```bash
python analyzer/main.py --repo-path /path/to/repository --verbose
```

### Examples

```bash
# Analyze a local repository
python analyzer/main.py --repo-path ../employee-management-portal

# Analyze with custom output
python analyzer/main.py -r ./workspace/project -o ./reports

# With verbose logging
python analyzer/main.py --repo-path /home/user/projects/myapp --verbose
```

### Command-Line Options

| Option | Shorthand | Description | Required |
|--------|-----------|-------------|----------|
| `--repo-path` | `-r` | Path to local repository | Yes |
| `--output-dir` | `-o` | Output directory for reports (default: `./reports`) | No |
| `--verbose` | `-v` | Enable verbose logging | No |

## Output

Analysis results are written to the output directory as JSON files.

### tech-stack.json

Contains detected technologies in the repository.

```json
{
  "repository": "employee-management-portal",
  "analysis_timestamp": "2026-07-03T12:34:56.789123",
  "languages": [
    "HTML",
    "CSS",
    "JavaScript"
  ],
  "frameworks": [
    "React"
  ],
  "backend": [],
  "frontend": [
    "HTML",
    "CSS",
    "JavaScript",
    "React"
  ],
  "testing": [
    "Playwright"
  ],
  "database": [],
  "devops": [
    "GitHub Actions"
  ],
  "package_managers": [
    "npm"
  ],
  "version_control": [
    "Git"
  ]
}
```

## Project Structure

```
repository-analyzer/
│
├── analyzer/
│   ├── __init__.py
│   ├── main.py                 # CLI entry point
│   └── analyzer_engine.py      # Central orchestrator
│
├── analyzers/
│   ├── __init__.py
│   └── tech_stack_analyzer.py  # Technology detection
│
├── models/
│   ├── __init__.py
│   └── report_models.py        # Report dataclasses
│
├── utils/
│   ├── __init__.py
│   ├── file_scanner.py         # File scanning utilities
│   ├── json_writer.py          # Report writing
│   └── constants.py            # Detection rules
│
├── reports/                    # Output directory (auto-created)
│
├── requirements.txt            # Python dependencies
├── README.md                   # This file
└── .gitignore
```

## Architecture

### Analyzer Engine

The `AnalyzerEngine` class provides a central coordination point for all analysis tasks. It's designed to be easily extensible:

```python
from analyzer.analyzer_engine import AnalyzerEngine

engine = AnalyzerEngine(repo_path)
reports = engine.analyze()  # Returns dict of all reports
```

### Adding New Analyzers

The architecture follows the Strategy pattern for easy extensibility. To add a new analyzer:

1. Create a new analyzer class in `analyzers/` directory
2. Implement an `analyze()` method that returns a report object
3. Register it in `AnalyzerEngine.analyze()` method
4. Create corresponding report model in `models/report_models.py`

Example:

```python
# analyzers/folder_analyzer.py
class FolderAnalyzer:
    def analyze(self) -> FolderAnalysisReport:
        """Analyze folder structure"""
        pass

# models/report_models.py
@dataclass
class FolderAnalysisReport:
    pass

# analyzer/analyzer_engine.py
def analyze(self) -> Dict[str, Any]:
    reports = {}
    # ... existing code ...
    
    # Add new analyzer
    folder_analyzer = FolderAnalyzer(self.repo_path)
    reports['folder_structure'] = folder_analyzer.analyze()
    
    return reports
```

### Current Analyzers

#### TechStackAnalyzer

Detects:
- **Languages**: HTML, CSS, JavaScript, TypeScript, Python, Java, etc.
- **Frameworks**: React, Vue, Angular, Express, Flask, Spring Boot, etc.
- **Frontend**: React, Vue, Angular, Bootstrap, etc.
- **Backend**: Node.js, Express, FastAPI, Flask, Django, etc.
- **Testing**: Playwright, Jest, Pytest, Mocha, Selenium, etc.
- **Databases**: MongoDB, MySQL, PostgreSQL, SQLite, Redis, etc.
- **DevOps**: Docker, Kubernetes, GitHub Actions, GitLab CI, etc.
- **Package Managers**: npm, yarn, pnpm, pip, Maven, Gradle, etc.
- **Version Control**: Git

Detection uses:
- File extensions
- Configuration files (package.json, requirements.txt, etc.)
- File content scanning (imports, keywords)
- Directory names
- Directory structures

### Future Analyzers (Architecture Ready)

The following analyzers can be added without modifying existing code:

- **FolderAnalyzer**: Analyze directory structure metrics
- **FileAnalyzer**: Deep file-level analysis
- **ClassAnalyzer**: Detect classes and their relationships (AST-based)
- **MethodAnalyzer**: Extract method signatures
- **FunctionAnalyzer**: Analyze function definitions
- **DependencyAnalyzer**: Map dependency relationships
- **ImportAnalyzer**: Track imports and dependencies
- **ComplexityAnalyzer**: Calculate code complexity metrics
- **SecurityAnalyzer**: Detect security vulnerabilities

## Coding Standards

- **Object-Oriented Design**: Follows OOP principles
- **SOLID Principles**: Single Responsibility, Open/Closed, etc.
- **Type Hints**: Full type annotations throughout
- **Dataclasses**: For structured data models
- **Pathlib**: For all file path operations
- **Logging**: Comprehensive logging with levels
- **Error Handling**: Graceful error handling throughout

## Example Workflow

```python
from pathlib import Path
from analyzer.analyzer_engine import AnalyzerEngine
from utils.json_writer import JsonWriter

# Analyze repository
repo_path = Path('/path/to/project')
engine = AnalyzerEngine(repo_path)
reports = engine.analyze()

# Write reports
writer = JsonWriter(Path('./reports'))
writer.write_report_from_dataclass(reports['tech_stack'], 'tech-stack.json')

# Access report data
tech_report = reports['tech_stack']
print(f"Languages: {tech_report.languages}")
print(f"Frameworks: {tech_report.frameworks}")
```

## Logging

The analyzer uses Python's built-in logging module. Log levels:

- **DEBUG**: Detailed diagnostic information (verbose mode)
- **INFO**: General information about analysis progress
- **WARNING**: Warnings (permission denied, skipped files)
- **ERROR**: Error conditions

Enable debug logging with `--verbose` flag.

## Performance

- Efficient recursive scanning with excluded directory optimization
- Minimal memory footprint (no external dependencies)
- Fast analysis even for large repositories
- Excluded directories: node_modules, .git, __pycache__, etc.

## Exit Codes

- `0`: Successful analysis
- `1`: Analysis failed
- `130`: Interrupted by user (Ctrl+C)

## Compatibility

- Python 3.11+ only
- Cross-platform (Windows, macOS, Linux)
- Uses pathlib for platform-independent paths

## License

MIT License

## Contributing

To add new analyzers or features:

1. Create analyzer class following existing pattern
2. Create report dataclass in models
3. Register in AnalyzerEngine
4. Ensure full type hints
5. Add comprehensive logging
6. Follow SOLID principles
