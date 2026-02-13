# Quick Start Guide

Get started with the Intelligent Accessibility Assistant in 5 minutes.

## Installation

```bash
# Navigate to project directory
cd "c:\Users\jafar.ibrahim\Amazon Q\Intelligent Accessibility Agent"

# Install the package
pip install -e .

# Install Playwright browsers
playwright install chromium
```

## Your First Test

### Test the Sample Page

```bash
# Test the included sample page
iaa test file:///$(pwd)/examples/sample-page.html
```

This will:
- Find 2 critical accessibility issues (missing alt text, missing label)
- Generate an HTML report: `accessibility-report.html`
- Display a summary in your terminal

### Test a Live Website

```bash
iaa test https://example.com
```

### View the Report

Open `accessibility-report.html` in your browser to see:
- Visual summary dashboard
- Detailed issue descriptions
- AI-powered explanations
- Suggested code fixes
- WCAG references

## Common Commands

```bash
# Generate JSON report
iaa test https://example.com --format json --output report.json

# Disable AI enhancements
iaa test https://example.com --no-ai

# See the browser (non-headless)
iaa test https://example.com --headed

# Fail CI if any critical issues found
iaa test https://example.com --fail-on critical --fail-threshold 0

# Check version
iaa version
```

## Understanding the Output

### Terminal Summary
```
┏━━━━━━━━━━┳━━━━━━━┓
┃ Severity ┃ Count ┃
┡━━━━━━━━━━╇━━━━━━━┩
│ Critical │   2   │
│ Serious  │   3   │
│ Moderate │   1   │
│ Minor    │   0   │
│ Total    │   6   │
└──────────┴───────┘
```

### Exit Codes
- `0` = Pass (no issues above threshold)
- `1` = Fail (issues exceed threshold)
- `2` = System error

## Next Steps

1. **Read the full documentation**: See [README.md](README.md)
2. **Understand the architecture**: See [ARCHITECTURE.md](ARCHITECTURE.md)
3. **Learn advanced usage**: See [EXAMPLES.md](EXAMPLES.md)
4. **Integrate with CI/CD**: See [.github/workflows/ci.yml](.github/workflows/ci.yml)
5. **Create custom modules**: See [CONTRIBUTING.md](CONTRIBUTING.md)

## Troubleshooting

### "Command not found: iaa"

```bash
# Reinstall in development mode
pip install -e .
```

### "Browser not found"

```bash
# Install Playwright browsers
playwright install chromium
```

### "Module not found: iaa"

```bash
# Ensure you're in the project directory
cd "c:\Users\jafar.ibrahim\Amazon Q\Intelligent Accessibility Agent"

# Reinstall
pip install -e .
```

## Getting Help

- Check [EXAMPLES.md](EXAMPLES.md) for usage examples
- Check [HOW_IT_WORKS.md](HOW_IT_WORKS.md) for technical details
- Open an issue on GitHub

Happy testing! 🚀
