# Usage Examples

## Basic Usage

### Test a Website

```bash
iaa test https://example.com
```

This will:
1. Launch a headless browser
2. Run accessibility checks
3. Generate an HTML report
4. Display summary in terminal

### Test Local HTML File

```bash
iaa test file:///path/to/your/page.html
```

### Test with Custom Output

```bash
iaa test https://example.com --output my-report.html
```

## Output Formats

### JSON Report

```bash
iaa test https://example.com --format json --output report.json
```

Output structure:
```json
{
  "target": "https://example.com",
  "timestamp": "2024-01-15T10:30:00",
  "summary": {
    "total_issues": 12,
    "critical": 3,
    "serious": 5,
    "moderate": 3,
    "minor": 1
  },
  "issues": [...]
}
```

### HTML Report

```bash
iaa test https://example.com --format html --output report.html
```

Generates a beautiful, interactive HTML report with:
- Visual summary dashboard
- Color-coded severity levels
- AI explanations
- Suggested fixes
- WCAG references

## AI Enhancement

### Disable AI

```bash
iaa test https://example.com --no-ai
```

### Use Online AI (requires API key)

```bash
export OPENAI_API_KEY=sk-...
iaa test https://example.com --ai-enabled --online-ai
```

### Offline AI (default)

```bash
iaa test https://example.com --ai-enabled --offline-ai
```

## CI/CD Integration

### Fail on Critical Issues

```bash
iaa test https://example.com --fail-on critical --fail-threshold 0
```

Exit codes:
- `0`: Pass (no issues above threshold)
- `1`: Fail (issues exceed threshold)
- `2`: System error

### Fail on Any Serious+ Issues

```bash
iaa test https://example.com --fail-on serious --fail-threshold 0
```

### Allow Up to 5 Moderate Issues

```bash
iaa test https://example.com --fail-on moderate --fail-threshold 5
```

## GitHub Actions Example

```yaml
name: Accessibility Check

on: [push, pull_request]

jobs:
  accessibility:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      
      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.11'
      
      - name: Install IAA
        run: |
          pip install intelligent-accessibility-assistant
          playwright install chromium
      
      - name: Run accessibility tests
        run: |
          iaa test https://staging.example.com \
            --format json \
            --output accessibility-report.json \
            --fail-on critical \
            --fail-threshold 0
      
      - name: Upload report
        uses: actions/upload-artifact@v3
        if: always()
        with:
          name: accessibility-report
          path: accessibility-report.json
```

## Advanced Usage

### Headed Mode (See Browser)

```bash
iaa test https://example.com --headed
```

Useful for debugging or demonstrations.

### Multiple Tests

```bash
# Test multiple pages
iaa test https://example.com/page1 --output report1.html
iaa test https://example.com/page2 --output report2.html
iaa test https://example.com/page3 --output report3.html
```

### Batch Testing Script

```bash
#!/bin/bash
urls=(
  "https://example.com"
  "https://example.com/about"
  "https://example.com/contact"
)

for url in "${urls[@]}"; do
  filename=$(echo $url | sed 's/[^a-zA-Z0-9]/-/g')
  iaa test "$url" --output "reports/${filename}.html"
done
```

## Python API Usage

```python
import asyncio
from iaa.core.engine import AccessibilityEngine
from iaa.modules.web import WebAccessibilityModule
from iaa.modules.ai.enhancer import AIEnhancer
from iaa.reporters.html_reporter import HTMLReporter

async def test_accessibility():
    # Initialize module
    web_module = WebAccessibilityModule(config={"headless": True})
    
    # Create engine
    engine = AccessibilityEngine(modules=[web_module])
    
    # Run tests
    result = await engine.execute("https://example.com")
    
    # Enhance with AI
    enhancer = AIEnhancer(offline=True)
    result.issues = await enhancer.enhance_issues(result.issues)
    
    # Generate report
    reporter = HTMLReporter()
    reporter.generate(result, Path("report.html"))
    
    print(f"Found {result.total_issues} issues")
    print(f"Critical: {result.critical_count}")

# Run
asyncio.run(test_accessibility())
```

## Custom Module Example

```python
from iaa.core.module import AccessibilityModule
from iaa.core.models import AccessibilityIssue, Severity, Category

class CustomModule(AccessibilityModule):
    @property
    def name(self) -> str:
        return "custom_checker"
    
    async def run(self, target: str) -> list[AccessibilityIssue]:
        issues = []
        
        # Your custom logic here
        # Example: Check for specific pattern
        if "bad-pattern" in target:
            issues.append(AccessibilityIssue(
                rule_id="custom-rule-1",
                category=Category.BEST_PRACTICE,
                severity=Severity.MODERATE,
                description="Custom accessibility check failed",
                recommendation="Fix the custom issue"
            ))
        
        return issues

# Use it
from iaa.core.engine import AccessibilityEngine

async def test_with_custom():
    custom = CustomModule()
    engine = AccessibilityEngine(modules=[custom])
    result = await engine.execute("https://example.com")
    print(f"Issues: {result.total_issues}")

asyncio.run(test_with_custom())
```

## Troubleshooting

### Browser Not Found

```bash
# Install Playwright browsers
playwright install chromium
```

### Permission Denied

```bash
# On Linux/Mac, ensure execute permissions
chmod +x venv/bin/iaa
```

### Import Errors

```bash
# Reinstall in development mode
pip install -e .
```

## Tips and Best Practices

1. **Start with Critical**: Focus on `--fail-on critical` first
2. **Incremental Improvement**: Gradually lower threshold as you fix issues
3. **Regular Testing**: Run in CI on every commit
4. **Review AI Suggestions**: Always manually review AI-generated fixes
5. **Use Offline Mode**: For sensitive applications, use `--offline-ai`
6. **Save Reports**: Archive reports for compliance tracking
