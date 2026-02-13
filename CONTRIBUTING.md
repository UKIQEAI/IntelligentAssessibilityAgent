# Contributing to Intelligent Accessibility Assistant

Thank you for your interest in contributing to IAA!

## Development Setup

```bash
# Clone the repository
git clone https://github.com/yourusername/intelligent-accessibility-assistant.git
cd intelligent-accessibility-assistant

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install in development mode
pip install -e ".[dev]"

# Install Playwright browsers
playwright install
```

## Code Standards

- Follow PEP 8 style guidelines
- Use type hints for all functions
- Include docstrings for all public APIs
- Write tests for new features
- Run `black` for formatting
- Run `mypy` for type checking

## Testing

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=iaa --cov-report=html
```

## Creating New Modules

Extend `AccessibilityModule` to create custom testing modules:

```python
from iaa.core.module import AccessibilityModule
from iaa.core.models import AccessibilityIssue

class MyModule(AccessibilityModule):
    @property
    def name(self) -> str:
        return "my_module"
    
    async def run(self, target: str) -> List[AccessibilityIssue]:
        # Implementation
        return []
```

## Pull Request Process

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Make your changes
4. Add tests
5. Run tests and linting
6. Commit your changes (`git commit -m 'Add amazing feature'`)
7. Push to the branch (`git push origin feature/amazing-feature`)
8. Open a Pull Request

## Code of Conduct

Be respectful, inclusive, and constructive in all interactions.
