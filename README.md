# GitHub Actions Mini Project

A simple calculator application demonstrating GitHub Actions CI/CD workflows.

## 📋 Project Overview

This project showcases various GitHub Actions workflows including:
- **CI Pipeline**: Automated testing across multiple Python versions
- **Code Quality**: Linting and formatting checks
- **Release Management**: Automated release workflows
- **Scheduled Tests**: Nightly test execution

## 🚀 Features

- Simple calculator with basic arithmetic operations
- Comprehensive unit tests using pytest
- Multiple GitHub Actions workflows
- Code coverage reporting
- Multi-version Python testing

## 📁 Project Structure

```
.
├── app.py                      # Main calculator application
├── test_calculator.py          # Unit tests
├── requirements.txt            # Python dependencies
├── README.md                   # This file
└── .github/
    └── workflows/
        ├── ci.yml              # Continuous Integration
        ├── lint.yml            # Code quality checks
        ├── release.yml         # Release automation
        └── scheduled-tests.yml # Scheduled test runs
```

## 🛠️ Setup

### Prerequisites

- Python 3.9 or higher
- pip (Python package manager)

### Installation

1. Clone the repository:
```bash
git clone <your-repo-url>
cd github_actions
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## 🧪 Running Tests

Run the test suite locally:
```bash
pytest test_calculator.py -v
```

Run tests with coverage:
```bash
pytest test_calculator.py --cov=app --cov-report=html
```

## 📊 GitHub Actions Workflows

### 1. CI Pipeline (`ci.yml`)
- Triggers on push and pull requests
- Tests across Python 3.9, 3.10, 3.11, and 3.12
- Generates coverage reports
- Uploads coverage to Codecov

### 2. Code Quality (`lint.yml`)
- Checks code formatting with Black
- Validates import sorting with isort
- Runs flake8 linting
- Triggers on push and pull requests

### 3. Release (`release.yml`)
- Triggers on GitHub releases or manual dispatch
- Runs full test suite
- Creates release artifacts
- Uploads artifacts for download

### 4. Scheduled Tests (`scheduled-tests.yml`)
- Runs daily at 2 AM UTC
- Can be manually triggered
- Executes full test suite with coverage

## 🎯 Usage

Run the calculator application:
```bash
python app.py
```

Example output:
```
Calculator Demo
==============================
10 + 5 = 15
10 - 5 = 5
10 * 5 = 50
10 / 5 = 2.0
```

## 📝 Workflow Triggers

| Workflow | Trigger Events |
|----------|---------------|
| CI Pipeline | Push, Pull Request |
| Code Quality | Push, Pull Request |
| Release | Release Created, Manual Dispatch |
| Scheduled Tests | Cron (Daily 2 AM UTC), Manual Dispatch |

## 🔧 Customization

### Adding New Workflows

1. Create a new `.yml` file in `.github/workflows/`
2. Define triggers using `on:` keyword
3. Add jobs and steps as needed
4. Commit and push to trigger the workflow

### Modifying Test Matrix

Edit `ci.yml` to change Python versions:
```yaml
strategy:
  matrix:
    python-version: ['3.9', '3.10', '3.11']
```

## 📚 Resources

- [GitHub Actions Documentation](https://docs.github.com/en/actions)
- [Python Testing with pytest](https://docs.pytest.org/)
- [GitHub Actions Marketplace](https://github.com/marketplace?type=actions)

## 📄 License

This project is open source and available for educational purposes.

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

---

**Note**: This is a demonstration project for learning GitHub Actions workflows.

