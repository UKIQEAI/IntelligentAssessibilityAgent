"""AI-powered code fix generator for accessibility issues."""

from typing import Optional
import httpx


class AIFixer:
    """Generates corrected code for accessibility issues."""
    
    def __init__(self, api_key: Optional[str] = None, offline: bool = False) -> None:
        """
        Initialize the AI fixer.
        
        Args:
            api_key: API key for AI service
            offline: Use offline mode with template-based fixes
        """
        self.api_key = api_key
        self.offline = offline
    
    async def generate_fix(
        self,
        rule_id: str,
        broken_code: str,
        wcag_reference: Optional[str] = None
    ) -> dict:
        """
        Generate corrected code for an accessibility issue.
        
        Args:
            rule_id: The accessibility rule identifier
            broken_code: The problematic code snippet
            wcag_reference: WCAG guideline reference
            
        Returns:
            Dictionary with corrected code and explanation
        """
        if self.offline or not self.api_key:
            return self._template_fix(rule_id, broken_code)
        
        return await self._ai_fix(rule_id, broken_code, wcag_reference)
    
    def _template_fix(self, rule_id: str, broken_code: str) -> dict:
        """Generate template-based fix without AI."""
        fixes = {
            "image-alt": {
                "corrected_code": broken_code.replace("<img ", '<img alt="Descriptive text here" '),
                "explanation": "Added alt attribute with placeholder text. Replace with actual description of the image content.",
                "minimal_change": True
            },
            "label": {
                "corrected_code": f'<label for="input-id">Label text</label>\n{broken_code.replace("<input ", "<input id=\"input-id\" ")}',
                "explanation": "Added a label element associated with the input. Update the label text and ensure the id is unique.",
                "minimal_change": True
            },
            "document-title": {
                "corrected_code": "<title>Page Title - Site Name</title>",
                "explanation": "Added a descriptive title element. Update with actual page and site name.",
                "minimal_change": True
            }
        }
        
        default = {
            "corrected_code": broken_code,
            "explanation": f"Manual review required for {rule_id}. Consult WCAG guidelines for specific remediation steps.",
            "minimal_change": False
        }
        
        return fixes.get(rule_id, default)
    
    async def _ai_fix(
        self,
        rule_id: str,
        broken_code: str,
        wcag_reference: Optional[str]
    ) -> dict:
        """Generate AI-powered fix using Ollama."""
        try:
            prompt = f"""You are an accessibility expert. Fix this HTML code to resolve the WCAG violation.

Rule: {rule_id}
Broken code: {broken_code}
WCAG: {wcag_reference or 'N/A'}

Provide ONLY the corrected HTML code with minimal changes. Be concise."""

            async with httpx.AsyncClient(timeout=30.0) as client:
                response = await client.post(
                    'http://localhost:11434/api/generate',
                    json={
                        "model": "phi3",
                        "prompt": prompt,
                        "stream": False
                    }
                )
                
                if response.status_code == 200:
                    result = response.json()
                    corrected = result.get('response', '').strip()
                    
                    return {
                        "corrected_code": corrected,
                        "explanation": "AI-generated fix using Ollama",
                        "minimal_change": True
                    }
        except Exception as e:
            print(f"Ollama error: {e}. Falling back to template mode.")
        
        return self._template_fix(rule_id, broken_code)
