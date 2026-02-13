# Enabling AI Features Guide

## Current Status: AI Already Enabled! ✅

Your framework **already has AI features enabled** in **offline mode**. Check your HTML reports - they include:
- 🤖 AI Explanations
- ✨ Suggested Fixes
- Impact Descriptions

## AI Modes

### 1. Offline AI (Default - Currently Active)

**What it does:**
- Template-based explanations from curated knowledge base
- Instant results (no API calls)
- Privacy-preserving (no data leaves your machine)
- No costs
- Works in air-gapped environments

**Usage:**
```bash
# Explicitly enable offline AI (default)
iaa test https://site.com --ai-enabled --offline-ai

# Or just use defaults
iaa test https://site.com
```

**Pros:**
- ✅ Zero latency
- ✅ No API costs
- ✅ Complete privacy
- ✅ Deterministic results
- ✅ Works offline

**Cons:**
- ❌ Less context-aware than online AI
- ❌ Template-based (not dynamic)

### 2. No AI

**Usage:**
```bash
iaa test https://site.com --no-ai
```

Reports will only show raw axe-core violations without explanations.

### 3. Online AI (Future Enhancement)

**What it would do:**
- Context-aware explanations using LLMs
- Intelligent code remediation
- Custom explanations based on your specific code
- More detailed impact analysis

**How to Enable:**

#### Option A: OpenAI Integration

1. **Install OpenAI SDK:**
```bash
pip install openai
```

2. **Set API Key:**
```bash
export OPENAI_API_KEY=sk-...
```

3. **Update `src/iaa/modules/ai/explainer.py`:**
```python
async def _ai_explain(self, rule_id, description, element, wcag_reference):
    import openai
    
    prompt = f"""
    Explain this accessibility issue in plain language:
    
    Rule: {rule_id}
    Description: {description}
    Code: {element}
    WCAG: {wcag_reference}
    
    Provide:
    1. Plain language explanation
    2. Impact on users
    3. How to fix it
    """
    
    response = await openai.ChatCompletion.acreate(
        model="gpt-4",
        messages=[{"role": "user", "content": prompt}]
    )
    
    return {
        "explanation": response.choices[0].message.content,
        "impact": "AI-generated impact analysis",
        "wcag_reference": wcag_reference
    }
```

4. **Run with online AI:**
```bash
iaa test https://site.com --ai-enabled --online-ai
```

#### Option B: Anthropic Claude Integration

1. **Install Anthropic SDK:**
```bash
pip install anthropic
```

2. **Set API Key:**
```bash
export ANTHROPIC_API_KEY=sk-ant-...
```

3. **Update `src/iaa/modules/ai/explainer.py`:**
```python
async def _ai_explain(self, rule_id, description, element, wcag_reference):
    import anthropic
    
    client = anthropic.Anthropic(api_key=self.api_key)
    
    message = client.messages.create(
        model="claude-3-sonnet-20240229",
        max_tokens=1024,
        messages=[{
            "role": "user",
            "content": f"Explain this accessibility issue: {description}"
        }]
    )
    
    return {
        "explanation": message.content[0].text,
        "impact": "AI-generated impact",
        "wcag_reference": wcag_reference
    }
```

#### Option C: Local LLM (Ollama)

1. **Install Ollama:**
```bash
# Download from https://ollama.ai
ollama pull llama2
```

2. **Update `src/iaa/modules/ai/explainer.py`:**
```python
async def _ai_explain(self, rule_id, description, element, wcag_reference):
    import requests
    
    response = requests.post('http://localhost:11434/api/generate', json={
        "model": "llama2",
        "prompt": f"Explain this accessibility issue: {description}",
        "stream": False
    })
    
    return {
        "explanation": response.json()['response'],
        "impact": "AI-generated impact",
        "wcag_reference": wcag_reference
    }
```

3. **Run:**
```bash
iaa test https://site.com --ai-enabled --online-ai
```

## Comparison

| Feature | Offline AI | Online AI |
|---------|-----------|-----------|
| Speed | Instant | 1-3 seconds per issue |
| Cost | Free | API costs apply |
| Privacy | 100% private | Data sent to API |
| Quality | Good (templates) | Excellent (context-aware) |
| Customization | Limited | Highly customizable |
| Offline Support | ✅ Yes | ❌ No |

## Recommendations

### For Most Users: Use Offline AI (Default)
- Fast, free, and private
- Good enough for 90% of use cases
- Already provides helpful explanations

### For Advanced Users: Implement Online AI
- Better for complex issues
- More detailed explanations
- Custom to your specific code

### For CI/CD: Disable AI
```bash
iaa test https://site.com --no-ai --format json
```
- Faster execution
- Smaller reports
- Focus on raw violations

## Testing AI Features

### Test Offline AI (Current)
```bash
iaa test examples/sample-page.html
# Open accessibility-report.html
# Look for "🤖 AI Explanation" sections
```

### Test Without AI
```bash
iaa test examples/sample-page.html --no-ai
# Report will have no AI sections
```

### Test Online AI (After Implementation)
```bash
export OPENAI_API_KEY=sk-...
iaa test examples/sample-page.html --online-ai
# AI explanations will be more detailed
```

## Summary

**You already have AI features working!** The offline mode provides:
- ✅ Plain-language explanations
- ✅ Impact descriptions  
- ✅ Code fix suggestions
- ✅ WCAG references

Check your HTML reports - the AI sections are already there with helpful information.

For even better AI, implement online integration with OpenAI/Anthropic/Ollama using the examples above.
