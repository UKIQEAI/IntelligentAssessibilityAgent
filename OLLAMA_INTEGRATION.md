# Ollama Integration Guide

## ✅ Ollama Integration Complete!

The framework now supports **local AI** using Ollama running on your system.

## Prerequisites

### 1. Install Ollama
Download from: https://ollama.ai

### 2. Pull a Model
```bash
ollama pull llama3.2
```

Or use any other model:
```bash
ollama pull llama2
ollama pull mistral
ollama pull codellama
```

### 3. Verify Ollama is Running
```bash
ollama list
```

You should see your installed models.

## Usage

### Enable Online AI with Ollama
```bash
iaa test https://example.com --ai-enabled --online-ai
```

The framework will:
1. Detect accessibility issues with axe-core
2. Send each issue to Ollama for AI explanation
3. Generate intelligent code fixes using Ollama
4. Create enhanced reports with AI insights

### Compare Modes

**Offline AI (Fast, Template-based):**
```bash
iaa test https://example.com --ai-enabled --offline-ai
```
- Instant results
- Template-based explanations
- No Ollama required

**Online AI (Intelligent, Context-aware):**
```bash
iaa test https://example.com --ai-enabled --online-ai
```
- Ollama-powered explanations
- Context-aware fixes
- More detailed insights
- Requires Ollama running

**No AI (Fastest):**
```bash
iaa test https://example.com --no-ai
```
- Raw axe-core violations only
- No explanations

## Configuration

### Change Ollama Model

Edit `src/iaa/modules/ai/explainer.py` and `src/iaa/modules/ai/fixer.py`:

```python
"model": "llama3.2"  # Change to your preferred model
```

Available models:
- `llama3.2` (recommended, fast)
- `llama2` (good balance)
- `mistral` (fast, efficient)
- `codellama` (best for code fixes)

### Change Ollama URL

If Ollama is running on a different host/port:

```python
'http://localhost:11434/api/generate'  # Change URL here
```

## Testing

### Test with Sample Page
```bash
# With Ollama AI
iaa test examples/sample-page.html --online-ai --output ollama-report.html

# Compare with offline AI
iaa test examples/sample-page.html --offline-ai --output offline-report.html
```

### Test with Live Website
```bash
iaa test www.aib.ie --online-ai --output aib-ollama.html --fail-threshold 100
```

## How It Works

1. **Issue Detection**: axe-core finds accessibility violations
2. **AI Enhancement**: Each issue is sent to Ollama with:
   - Rule ID
   - Description
   - Code snippet
   - WCAG reference
3. **AI Response**: Ollama generates:
   - Plain-language explanation
   - Impact analysis
   - Code fix suggestions
4. **Report Generation**: Enhanced HTML report with AI insights

## Performance

- **Offline AI**: <0.1s per issue
- **Ollama AI**: 1-3s per issue (depends on model and hardware)
- **Recommendation**: Use `--fail-threshold` to limit issues for faster results

Example:
```bash
# Only process critical issues for speed
iaa test https://site.com --online-ai --fail-on critical
```

## Troubleshooting

### "Connection refused" Error
**Problem**: Ollama is not running

**Solution**:
```bash
# Start Ollama
ollama serve
```

### Slow Performance
**Problem**: Large model or many issues

**Solutions**:
1. Use a smaller model: `ollama pull llama3.2`
2. Limit issues: `--fail-threshold 10`
3. Test fewer pages
4. Use offline AI for CI/CD

### Model Not Found
**Problem**: Model not installed

**Solution**:
```bash
ollama pull llama3.2
```

## Example Output

With Ollama enabled, your reports will include:

**AI Explanation:**
> "This ARIA role violation occurs when a menubar element doesn't contain the required menuitem children. Screen reader users won't be able to navigate the menu properly, as the semantic structure is broken. This prevents keyboard-only users from accessing menu options."

**AI Fix:**
```html
<!-- Before -->
<ul role="menubar"></ul>

<!-- After (AI-generated) -->
<ul role="menubar">
  <li role="menuitem">Menu Item 1</li>
  <li role="menuitem">Menu Item 2</li>
</ul>
```

## Best Practices

1. **Development**: Use `--online-ai` for detailed insights
2. **CI/CD**: Use `--offline-ai` or `--no-ai` for speed
3. **Large Sites**: Use `--fail-threshold` to limit AI processing
4. **Model Selection**: `llama3.2` for speed, `codellama` for code quality

## Summary

✅ Ollama integration complete
✅ Local AI (no external API calls)
✅ Privacy-preserving
✅ Context-aware explanations
✅ Intelligent code fixes
✅ Automatic fallback to offline mode

Run your first Ollama-powered test:
```bash
iaa test https://example.com --online-ai
```
