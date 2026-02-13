"""AI enhancement wrapper for accessibility testing."""

from typing import List, Optional
from iaa.core.models import AccessibilityIssue
from iaa.modules.ai.explainer import AIExplainer
from iaa.modules.ai.fixer import AIFixer


class AIEnhancer:
    """Enhances accessibility issues with AI-generated explanations and fixes."""
    
    def __init__(
        self,
        api_key: Optional[str] = None,
        offline: bool = False,
        enabled: bool = True
    ) -> None:
        """
        Initialize the AI enhancer.
        
        Args:
            api_key: API key for AI service
            offline: Use offline mode
            enabled: Enable/disable AI enhancement
        """
        self.enabled = enabled
        self.explainer = AIExplainer(api_key=api_key, offline=offline)
        self.fixer = AIFixer(api_key=api_key, offline=offline)
    
    async def enhance_issues(
        self,
        issues: List[AccessibilityIssue]
    ) -> List[AccessibilityIssue]:
        """
        Enhance issues with AI explanations and fixes.
        
        Args:
            issues: List of accessibility issues to enhance
            
        Returns:
            Enhanced list of issues with AI data populated
        """
        if not self.enabled:
            return issues
        
        for issue in issues:
            # Generate explanation
            explanation = await self.explainer.explain(
                rule_id=issue.rule_id,
                description=issue.description,
                element=issue.element,
                wcag_reference=issue.wcag_reference
            )
            
            issue.ai_explanation = explanation.get("explanation")
            issue.impact = explanation.get("impact")
            
            # Generate fix if element code is available
            if issue.element:
                fix = await self.fixer.generate_fix(
                    rule_id=issue.rule_id,
                    broken_code=issue.element,
                    wcag_reference=issue.wcag_reference
                )
                issue.ai_fix = fix.get("corrected_code")
        
        return issues
