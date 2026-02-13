# How the Intelligent Accessibility Assistant Works

## Executive Summary

The Intelligent Accessibility Assistant (IAA) is a Python framework that combines traditional rule-based accessibility testing with AI-powered explanations and remediation. It tests web applications for WCAG compliance and provides actionable insights to developers.

## System Architecture

### 1. Modular Plugin System

The framework is built on a plugin architecture where each testing capability is a separate module:

```
AccessibilityModule (Abstract Base Class)
    ├── WebAccessibilityModule (Playwright + axe-core)
    ├── MobileAccessibilityModule (Appium - future)
    └── CustomModules (User-defined)
```

Each module implements a simple interface:
- `run(target)`: Execute tests and return issues
- `name`: Module identifier
- `cleanup()`: Resource cleanup

### 2. Core Engine Orchestration

The `AccessibilityEngine` orchestrates all modules:

```python
engine = AccessibilityEngine(modules=[web_module, mobile_module])
result = await engine.execute("https://example.com")
```

**What happens:**
1. Engine iterates through each module
2. Each module runs independently
3. Issues are collected into a unified list
4. Results are aggregated into a `TestResult` object
5. Timing and metadata are captured

### 3. Web Testing Flow

When testing a web page:

**Step 1: Browser Launch**
- Playwright launches Chromium in headless mode
- Isolated browser context created (no cookies/cache)
- Page navigation with network idle wait

**Step 2: axe-core Injection**
- JavaScript accessibility engine injected into page
- Runs comprehensive WCAG checks:
  - Missing alt text on images
  - Form inputs without labels
  - Missing page titles
  - Color contrast issues
  - ARIA violations
  - Keyboard accessibility

**Step 3: Custom Checks**
- Keyboard navigation validation
- Focus order testing
- Additional heuristics

**Step 4: Issue Collection**
- Each violation converted to `AccessibilityIssue` object
- Severity mapped (critical, serious, moderate, minor)
- Element selectors captured
- WCAG references attached

### 4. AI Enhancement Layer (Optional)

The AI layer enriches raw violations with human-friendly context:

#### AIExplainer
Transforms technical violations into plain language:

**Input:**
```
Rule: image-alt
Element: <img src="logo.png">
```

**Output:**
```json
{
  "explanation": "Images without alternative text are invisible to screen readers...",
  "impact": "Critical - Screen reader users will miss important visual information",
  "wcag_reference": "WCAG 2.1 - 1.1.1 Non-text Content"
}
```

#### AIFixer
Generates corrected code:

**Input:**
```html
<img src="logo.png">
```

**Output:**
```html
<img src="logo.png" alt="Company logo">
```

**Modes:**
- **Offline (default)**: Template-based fixes from curated knowledge base
- **Online (opt-in)**: LLM-powered context-aware fixes

### 5. Data Models

#### AccessibilityIssue
```python
@dataclass
class AccessibilityIssue:
    rule_id: str              # e.g., "image-alt"
    category: Category        # WCAG_A, WCAG_AA, ARIA, etc.
    severity: Severity        # critical, serious, moderate, minor
    description: str          # Human-readable description
    wcag_reference: str       # Link to WCAG documentation
    element: str              # HTML snippet
    selector: str             # CSS selector
    recommendation: str       # How to fix
    ai_explanation: str       # AI-generated explanation
    ai_fix: str              # AI-generated corrected code
```

#### TestResult
```python
@dataclass
class TestResult:
    target: str                    # URL tested
    timestamp: datetime            # When test ran
    issues: List[AccessibilityIssue]
    total_issues: int
    critical_count: int
    serious_count: int
    duration_seconds: float
```

### 6. Reporting System

Three reporter types transform `TestResult` into output:

#### JSONReporter
- Structured data for programmatic processing
- CI/CD integration
- Archival and trending

#### HTMLReporter
- Beautiful visual report using Jinja2 templates
- Color-coded severity levels
- Expandable issue details
- AI explanations inline
- WCAG reference links

#### MarkdownReporter (future)
- Documentation-friendly format
- Git-friendly diffs
- README integration

### 7. CLI Interface

Built with Typer for rich terminal experience:

```bash
iaa test https://example.com \
  --format html \
  --output report.html \
  --ai-enabled \
  --fail-on critical \
  --fail-threshold 0
```

**CLI Flow:**
1. Parse arguments and options
2. Initialize modules with config
3. Create engine with modules
4. Execute tests asynchronously
5. Optionally enhance with AI
6. Generate report in requested format
7. Display summary table in terminal
8. Check exit conditions
9. Return appropriate exit code

### 8. Exit Code Logic

For CI/CD integration:

```python
if critical_count > threshold:
    exit(1)  # Fail the build
elif serious_count > threshold:
    exit(1)  # Fail the build
else:
    exit(0)  # Pass
```

Configurable via:
- `--fail-on`: Which severity level triggers failure
- `--fail-threshold`: How many issues are acceptable

## Execution Flow Example

Let's trace a complete test:

```bash
iaa test https://example.com --format html --ai-enabled
```

**1. CLI Initialization (cli.py)**
```
Parse arguments → target="https://example.com", format="html", ai_enabled=True
```

**2. Module Setup**
```
Create WebAccessibilityModule(headless=True)
Create AccessibilityEngine([web_module])
```

**3. Test Execution**
```
engine.execute("https://example.com")
  → web_module.run("https://example.com")
    → Launch Playwright browser
    → Navigate to URL
    → Inject axe-core
    → Run accessibility checks
    → Return [Issue1, Issue2, Issue3]
  → Aggregate results
  → Return TestResult
```

**4. AI Enhancement**
```
AIEnhancer.enhance_issues([Issue1, Issue2, Issue3])
  → For each issue:
    → AIExplainer.explain(issue)
    → AIFixer.generate_fix(issue.element)
    → Attach to issue object
  → Return enhanced issues
```

**5. Report Generation**
```
HTMLReporter.generate(result, "report.html")
  → Render Jinja2 template
  → Inject result data
  → Write to file
```

**6. Terminal Output**
```
Display summary table:
  Critical: 2
  Serious: 3
  Moderate: 1
  Total: 6
```

**7. Exit**
```
Check: critical_count (2) > threshold (0)
Exit code: 1 (fail)
```

## Key Design Decisions

### Why Async?
- Browser operations are I/O-bound
- Enables future parallel testing
- Better resource utilization
- Non-blocking AI calls

### Why Plugin Architecture?
- Easy to add new platforms (mobile, desktop)
- Users can create custom modules
- Core remains stable
- Independent testing of modules

### Why Offline AI by Default?
- Privacy-preserving
- No API costs
- Zero latency
- Works in air-gapped environments
- Deterministic results

### Why Both Rule-Based and AI?
- Rule-based: Accurate, fast, deterministic
- AI: Context-aware, educational, flexible
- Best of both worlds

## Performance Characteristics

- **Startup**: ~2 seconds (browser launch)
- **Per-page**: ~3-5 seconds (depends on page complexity)
- **AI Enhancement**: +0.1 seconds per issue (offline), +1-2 seconds (online)
- **Report Generation**: <0.1 seconds

## Extensibility Points

### 1. Custom Testing Modules
```python
class PDFAccessibilityModule(AccessibilityModule):
    async def run(self, target: str) -> List[AccessibilityIssue]:
        # Check PDF for accessibility
        return issues
```

### 2. Custom AI Providers
```python
class LocalLLMExplainer(AIExplainer):
    async def _ai_explain(self, ...):
        # Use Ollama, LM Studio, etc.
        return explanation
```

### 3. Custom Reporters
```python
class SARIFReporter:
    def generate(self, result: TestResult) -> str:
        # Generate SARIF format for security tools
        return sarif_json
```

## Future Enhancements

1. **Parallel Testing**: Test multiple pages simultaneously
2. **Visual Regression**: Screenshot comparison for accessibility
3. **Screen Reader Simulation**: Actual NVDA/JAWS output
4. **Mobile Testing**: Appium integration for iOS/Android
5. **Video Analysis**: Caption and audio description validation
6. **PDF Testing**: Document accessibility
7. **VPAT Generation**: Automated compliance documentation
8. **Dashboard**: Web UI for result visualization

## Conclusion

The IAA framework provides a solid foundation for accessibility testing by:
- Combining proven rule-based engines with AI enhancement
- Maintaining modularity and extensibility
- Prioritizing privacy and security
- Enabling seamless CI/CD integration
- Providing actionable, educational feedback

It's designed to grow with your needs while remaining simple to use.
