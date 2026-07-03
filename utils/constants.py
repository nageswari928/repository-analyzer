"""
Detection rules and constants for technology analysis.

Defines patterns and rules for detecting technologies, frameworks,
and tools in repositories.
"""

# File extensions mapping to languages
LANGUAGE_EXTENSIONS = {
    '.js': 'JavaScript',
    '.jsx': 'JavaScript',
    '.ts': 'TypeScript',
    '.tsx': 'TypeScript',
    '.py': 'Python',
    '.java': 'Java',
    '.html': 'HTML',
    '.htm': 'HTML',
    '.css': 'CSS',
    '.scss': 'SCSS',
    '.sass': 'SASS',
    '.less': 'LESS',
    '.json': 'JSON',
    '.yaml': 'YAML',
    '.yml': 'YAML',
    '.xml': 'XML',
    '.sql': 'SQL',
    '.sh': 'Shell',
    '.bash': 'Bash',
    '.groovy': 'Groovy',
    '.kt': 'Kotlin',
    '.go': 'Go',
    '.rs': 'Rust',
    '.php': 'PHP',
    '.rb': 'Ruby',
}

# Configuration files to technology mapping
CONFIG_FILE_DETECTION = {
    'package.json': ('Node.js', 'npm'),
    'package-lock.json': ('npm',),
    'yarn.lock': ('yarn',),
    'pnpm-lock.yaml': ('pnpm',),
    'requirements.txt': ('Python', 'pip'),
    'setup.py': ('Python',),
    'setup.cfg': ('Python',),
    'pyproject.toml': ('Python',),
    'Pipfile': ('Python',),
    'Gemfile': ('Ruby',),
    'composer.json': ('PHP',),
    'go.mod': ('Go',),
    'Cargo.toml': ('Rust',),
    'pom.xml': ('Java', 'Maven'),
    'build.gradle': ('Java', 'Gradle'),
    'gradle.properties': ('Gradle',),
    'Dockerfile': ('Docker',),
    'docker-compose.yml': ('Docker', 'Docker Compose'),
    'docker-compose.yaml': ('Docker', 'Docker Compose'),
    'kubernetes.yml': ('Kubernetes',),
    'k8s.yml': ('Kubernetes',),
    '.github/workflows': ('GitHub Actions',),
    '.gitlab-ci.yml': ('GitLab CI',),
    '.travis.yml': ('Travis CI',),
    'Jenkinsfile': ('Jenkins',),
    '.gitignore': ('Git',),
    '.git': ('Git',),
    'playwright.config.js': ('Playwright',),
    'playwright.config.ts': ('Playwright',),
    'jest.config.js': ('Jest',),
    'jest.config.ts': ('Jest',),
    'karma.conf.js': ('Karma',),
    'pytest.ini': ('Pytest',),
    'tox.ini': ('Pytest',),
    '.eslintrc': ('ESLint',),
    '.eslintrc.js': ('ESLint',),
    '.eslintrc.json': ('ESLint',),
    'tsconfig.json': ('TypeScript',),
    '.babelrc': ('Babel',),
    'webpack.config.js': ('Webpack',),
    'vite.config.js': ('Vite',),
    'vite.config.ts': ('Vite',),
    '.prettierrc': ('Prettier',),
    'Makefile': ('Make',),
    '.env': ('Environment Configuration',),
    '.env.example': ('Environment Configuration',),
}

# Framework detection by imports/keywords
FRAMEWORK_PATTERNS = {
    'React': {
        'imports': ['react', 'from react', 'import React'],
        'files': ['package.json'],
        'keywords': ['react', 'ReactDOM', 'jsx', 'tsx'],
    },
    'Vue': {
        'imports': ['vue', 'from vue', 'import Vue'],
        'files': ['package.json'],
        'keywords': ['vue', '.vue'],
    },
    'Angular': {
        'imports': ['@angular', 'from @angular', 'import @angular'],
        'files': ['angular.json', 'package.json'],
        'keywords': ['@angular', 'Angular'],
    },
    'Express': {
        'imports': ['express', 'from express', 'require(\'express\')'],
        'files': ['package.json'],
        'keywords': ['express'],
    },
    'FastAPI': {
        'imports': ['fastapi', 'from fastapi', 'from starlette'],
        'files': ['requirements.txt', 'setup.py'],
        'keywords': ['FastAPI', '@app.', 'APIRouter'],
    },
    'Flask': {
        'imports': ['flask', 'from flask', 'Flask'],
        'files': ['requirements.txt'],
        'keywords': ['flask', '@app.route'],
    },
    'Spring Boot': {
        'imports': ['org.springframework.boot', 'springframework'],
        'files': ['pom.xml', 'build.gradle'],
        'keywords': ['@SpringBootApplication', 'SpringApplication'],
    },
    'Next.js': {
        'imports': ['next', 'next/'],
        'files': ['next.config.js', 'package.json'],
        'keywords': ['next', 'getServerSideProps', 'getStaticProps'],
    },
    'Nuxt': {
        'imports': ['nuxt'],
        'files': ['nuxt.config.js', 'package.json'],
        'keywords': ['nuxt'],
    },
}

# Backend technologies
BACKEND_TECHNOLOGIES = {
    'Node.js', 'Express', 'FastAPI', 'Flask', 'Django', 'Spring Boot',
    'Ruby on Rails', 'Laravel', 'ASP.NET', 'Golang', 'Rust',
}

# Frontend technologies
FRONTEND_TECHNOLOGIES = {
    'React', 'Vue', 'Angular', 'HTML', 'CSS', 'JavaScript', 'TypeScript',
    'Next.js', 'Nuxt', 'Svelte', 'jQuery', 'Bootstrap',
}

# Testing frameworks
TESTING_TOOLS = {
    'Jest': ('jest', 'jest.config'),
    'Pytest': ('pytest', 'pytest.ini', 'conftest.py'),
    'Playwright': ('playwright', 'playwright.config'),
    'Selenium': ('selenium',),
    'Mocha': ('mocha',),
    'Jasmine': ('jasmine',),
    'Karma': ('karma',),
    'Cucumber': ('cucumber',),
    'TestNG': ('testng',),
    'JUnit': ('junit',),
    'Vitest': ('vitest',),
}

# Database technologies
DATABASE_TECHNOLOGIES = {
    'MongoDB': ('mongodb', 'mongo', '.mongodb'),
    'MySQL': ('mysql', 'mysql2'),
    'PostgreSQL': ('postgres', 'psycopg2', 'pg'),
    'SQLite': ('sqlite', 'sqlite3'),
    'Redis': ('redis',),
    'DynamoDB': ('dynamodb', 'boto3'),
    'Cassandra': ('cassandra',),
    'Oracle': ('oracle',),
    'MariaDB': ('mariadb',),
}

# DevOps and CI/CD tools
DEVOPS_TOOLS = {
    'Docker': ('docker', 'dockerfile'),
    'Docker Compose': ('docker-compose', 'docker_compose'),
    'Kubernetes': ('kubernetes', 'k8s', '.yml'),
    'GitHub Actions': ('.github/workflows',),
    'GitLab CI': ('.gitlab-ci',),
    'Travis CI': ('.travis.yml',),
    'Jenkins': ('Jenkinsfile',),
    'CircleCI': ('.circleci',),
}

# Package managers
PACKAGE_MANAGERS = {
    'npm': ('package.json', 'package-lock.json'),
    'yarn': ('yarn.lock',),
    'pnpm': ('pnpm-lock.yaml',),
    'pip': ('requirements.txt', 'setup.py', 'pyproject.toml'),
    'Maven': ('pom.xml',),
    'Gradle': ('build.gradle',),
    'Cargo': ('Cargo.toml',),
}

# Version control systems
VERSION_CONTROL = {
    'Git': ('.git', '.gitignore'),
}

# Directories to exclude from analysis
EXCLUDED_DIRS = {
    'node_modules',
    '.git',
    '.venv',
    'venv',
    'env',
    '__pycache__',
    '.pytest_cache',
    'dist',
    'build',
    '.next',
    '.nuxt',
    'coverage',
    '.coverage',
    '.vscode',
    '.idea',
    '.DS_Store',
    'target',
    'bin',
    'obj',
    '.gradle',
    '.m2',
}

# Files to exclude from deep analysis
EXCLUDED_FILES = {
    '.DS_Store',
    'Thumbs.db',
    '*.pyc',
    '*.pyo',
    '*.pyd',
    '.pytest_cache',
    '.coverage',
}
