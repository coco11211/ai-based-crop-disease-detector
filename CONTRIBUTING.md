# Contributing to Crop Disease Detector

Thank you for your interest in contributing to the Crop Disease Detector project! This document provides guidelines and instructions for contributing.

## Table of Contents

1. [Code of Conduct](#code-of-conduct)
2. [How Can I Contribute?](#how-can-i-contribute)
3. [Development Setup](#development-setup)
4. [Coding Standards](#coding-standards)
5. [Commit Guidelines](#commit-guidelines)
6. [Pull Request Process](#pull-request-process)
7. [Testing](#testing)
8. [Documentation](#documentation)

---

## Code of Conduct

### Our Pledge

We are committed to providing a welcoming and inclusive environment for all contributors.

### Our Standards

**Positive behavior includes:**
- Being respectful of differing viewpoints
- Accepting constructive criticism gracefully
- Focusing on what's best for the community
- Showing empathy towards others

**Unacceptable behavior includes:**
- Harassment or discriminatory language
- Trolling or insulting comments
- Publishing others' private information
- Other unprofessional conduct

---

## How Can I Contribute?

### Reporting Bugs

**Before submitting a bug report:**
- Check existing issues to avoid duplicates
- Gather relevant information (OS, Python version, error logs)
- Try to reproduce the bug

**Bug report should include:**
- Clear, descriptive title
- Steps to reproduce
- Expected vs actual behavior
- Screenshots if applicable
- System information
- Error logs from `logs/app.log`

### Suggesting Enhancements

**Enhancement suggestions should include:**
- Clear use case
- Benefits to users
- Possible implementation approach
- Examples from other applications (if applicable)

### Contributing Code

**Areas for contribution:**
- Bug fixes
- New features
- Performance improvements
- Documentation
- Tests
- UI/UX improvements

---

## Development Setup

### Prerequisites

- Python 3.9 or higher
- Git
- Virtual environment tool (venv, conda)

### Setup Steps

1. **Fork the repository**
   ```bash
   # Click "Fork" on GitHub
   ```

2. **Clone your fork**
   ```bash
   git clone https://github.com/YOUR_USERNAME/ai-based-crop-disease-detector.git
   cd ai-based-crop-disease-detector
   ```

3. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

4. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   pip install -r requirements-dev.txt  # If exists
   ```

5. **Run tests**
   ```bash
   python test_installation.py
   ```

6. **Create a branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```

---

## Coding Standards

### Python Style Guide

Follow **PEP 8** standards:

```python
# Good
def detect_disease(image_path, model):
    """
    Detect disease from image.

    Args:
        image_path (str): Path to image file
        model (Model): AI model instance

    Returns:
        dict: Detection results
    """
    result = model.predict(image_path)
    return result

# Bad
def detectDisease(imagePath,model):
    result=model.predict(imagePath)
    return result
```

### Naming Conventions

- **Classes:** `PascalCase` (e.g., `CropDiseaseModel`)
- **Functions/Methods:** `snake_case` (e.g., `detect_disease`)
- **Constants:** `UPPER_SNAKE_CASE` (e.g., `MODEL_INPUT_SIZE`)
- **Private methods:** `_leading_underscore` (e.g., `_preprocess_image`)

### Documentation

All public functions and classes must have docstrings:

```python
def export_pdf(filename, result):
    """
    Export detection result to PDF.

    This function creates a professional PDF report including
    the detection results, image, and recommendations.

    Args:
        filename (str): Output PDF filename
        result (dict): Detection result dictionary containing:
            - disease (str): Detected disease name
            - confidence (float): Confidence score 0-1
            - treatment (str): Treatment recommendations

    Returns:
        bool: True if export successful, False otherwise

    Raises:
        IOError: If file cannot be written
        ValueError: If result is invalid

    Example:
        >>> result = {'disease': 'Apple Scab', 'confidence': 0.95}
        >>> export_pdf('report.pdf', result)
        True
    """
    # Implementation
```

### Code Organization

```python
# 1. Standard library imports
import sys
import os
from pathlib import Path

# 2. Third-party imports
import numpy as np
from PyQt6.QtWidgets import QWidget

# 3. Local imports
from model import CropDiseaseModel
import config
```

### Error Handling

```python
# Good - Specific exceptions with logging
try:
    result = model.predict(image_path)
except FileNotFoundError:
    logger.error(f"Image not found: {image_path}")
    raise
except Exception as e:
    logger.error(f"Prediction failed: {e}")
    raise

# Bad - Bare except
try:
    result = model.predict(image_path)
except:
    pass
```

---

## Commit Guidelines

### Commit Message Format

```
<type>(<scope>): <subject>

<body>

<footer>
```

### Types

- **feat:** New feature
- **fix:** Bug fix
- **docs:** Documentation changes
- **style:** Code style changes (formatting)
- **refactor:** Code refactoring
- **test:** Adding tests
- **chore:** Maintenance tasks

### Examples

```bash
# Good commits
feat(model): add support for wheat disease detection
fix(ui): resolve crash when loading large images
docs(readme): update installation instructions
refactor(database): optimize query performance

# Bad commits
fixed stuff
update
changes
```

### Commit Best Practices

- Use present tense ("add feature" not "added feature")
- Use imperative mood ("move cursor" not "moves cursor")
- Limit first line to 72 characters
- Reference issues and pull requests

---

## Pull Request Process

### Before Submitting

1. **Update your branch**
   ```bash
   git checkout main
   git pull upstream main
   git checkout feature/your-feature
   git rebase main
   ```

2. **Run tests**
   ```bash
   python test_installation.py
   # Run any other tests
   ```

3. **Update documentation**
   - Update README.md if needed
   - Update docstrings
   - Add comments for complex logic

### Submitting Pull Request

1. **Push to your fork**
   ```bash
   git push origin feature/your-feature
   ```

2. **Create pull request on GitHub**
   - Clear title describing the change
   - Detailed description
   - Reference related issues
   - Include screenshots for UI changes

3. **PR Description Template**
   ```markdown
   ## Description
   Brief description of changes

   ## Motivation and Context
   Why is this change needed?

   ## How Has This Been Tested?
   Describe testing performed

   ## Screenshots (if applicable)

   ## Types of changes
   - [ ] Bug fix (non-breaking change which fixes an issue)
   - [ ] New feature (non-breaking change which adds functionality)
   - [ ] Breaking change (fix or feature that would cause existing functionality to change)

   ## Checklist
   - [ ] My code follows the code style of this project
   - [ ] I have updated the documentation accordingly
   - [ ] I have added tests to cover my changes
   - [ ] All new and existing tests passed
   ```

### Review Process

1. Maintainer reviews code
2. Address feedback if requested
3. Once approved, maintainer will merge

---

## Testing

### Running Tests

```bash
# Installation test
python test_installation.py

# Demo test
python demo.py
```

### Writing Tests

Create test files in `tests/` directory:

```python
# tests/test_model.py
import unittest
from model import CropDiseaseModel

class TestModel(unittest.TestCase):
    def setUp(self):
        self.model = CropDiseaseModel()

    def test_model_initialization(self):
        self.assertIsNotNone(self.model)
        self.assertEqual(len(self.model.classes), 25)

    def test_prediction(self):
        # Test with sample image
        pass

if __name__ == '__main__':
    unittest.main()
```

---

## Documentation

### Documentation Standards

- Clear and concise
- Include examples
- Keep up to date
- Use proper markdown formatting

### Documentation Files

- **README.md** - Project overview and quick start
- **INSTALLATION_GUIDE.md** - Detailed installation
- **USER_GUIDE.md** - User documentation
- **CONTRIBUTING.md** - This file
- **Code comments** - Inline documentation

---

## Questions?

If you have questions:

1. Check existing documentation
2. Search closed issues
3. Open a new issue with "Question:" prefix

---

## Recognition

Contributors will be recognized in:
- README.md contributors section
- Release notes
- GitHub contributors page

---

Thank you for contributing to Crop Disease Detector! 🌾
