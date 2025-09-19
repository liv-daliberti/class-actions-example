# Pytest GitHub Actions Example

This repository demonstrates how to set up a complete testing pipeline using pytest and GitHub Actions.

## Project Structure

```
├── src/
│   └── calculator.py          # Main application code
├── tests/
│   └── test_calculator.py     # Test suite
├── .github/
│   └── workflows/
│       └── pytest.yml         # GitHub Actions workflow
├── pytest.ini                 # Pytest configuration
└── README.md                  # This file
```

## Features Demonstrated

### Python Code (`src/calculator.py`)
- **Calculator class**: Basic arithmetic operations
- **StringUtils class**: String manipulation utilities
- **Utility functions**: Fibonacci sequence, prime number checking
- **Error handling**: Proper exception raising and handling

### Test Suite (`tests/test_calculator.py`)
- **Class-based tests**: Organized test methods in classes
- **Fixtures**: Reusable test data setup
- **Parametrized tests**: Testing multiple inputs efficiently
- **Exception testing**: Verifying error conditions
- **Test markers**: Categorizing tests (slow, integration, unit)
- **Edge case testing**: Boundary conditions and special cases

### GitHub Actions Workflow (`.github/workflows/pytest.yml`)
- **Multi-Python version testing**: Matrix strategy for Python 3.9-3.12
- **Dependency caching**: Faster builds with pip cache
- **Code quality checks**: Linting with flake8
- **Coverage reporting**: HTML, XML, and terminal coverage reports
- **Test result uploads**: Artifacts for test results and coverage
- **Security scanning**: Bandit for security vulnerabilities, Safety for dependency checks
- **Deployment pipeline**: Conditional deployment after successful tests
- **Multiple job types**: Unit tests, integration tests, security scans

## How to Use This Example

### 1. Local Development

```bash
# Install dependencies (already done via packager tool)
# Run tests
pytest

# Run with coverage
pytest --cov=src

# Run specific test categories
pytest -m integration  # Only integration tests
pytest -m "not slow"   # Skip slow tests

# Run with parallel execution
pytest -n auto
```

### 2. GitHub Actions Integration

The workflow automatically runs when:
- Code is pushed to `main` or `develop` branches
- Pull requests are created targeting `main`
- Manual trigger via `workflow_dispatch`

### 3. Test Categories

- **Unit tests**: Fast, isolated tests for individual functions
- **Integration tests**: Tests that verify component interaction
- **Slow tests**: Tests that may take longer (marked for conditional execution)

### 4. Coverage Reports

The workflow generates multiple coverage report formats:
- **Terminal**: Immediate feedback in CI logs
- **HTML**: Detailed interactive coverage report
- **XML**: For integration with coverage services like Codecov

### 5. Security Features

- **Bandit**: Static security analysis for Python code
- **Safety**: Checks for known security vulnerabilities in dependencies

## Key GitHub Actions Features Demonstrated

1. **Matrix Strategy**: Tests across multiple Python versions
2. **Conditional Execution**: Different jobs for different scenarios
3. **Artifact Management**: Saves test results and coverage reports
4. **Caching**: Speeds up builds by caching pip dependencies
5. **Security Integration**: Automated security scanning
6. **Deployment Pipeline**: Conditional deployment after successful tests

## Customization Points

- Modify Python versions in the matrix strategy
- Add more test markers for different test categories
- Customize coverage thresholds
- Add additional security tools
- Integrate with external services (Codecov, Slack notifications, etc.)

This example provides a solid foundation for any Python project requiring robust CI/CD with GitHub Actions and pytest.