"""Web accessibility testing module using Playwright and axe-core."""

import os
from pathlib import Path
from typing import List
from playwright.async_api import async_playwright, Page
from iaa.core.module import AccessibilityModule
from iaa.core.models import AccessibilityIssue, Severity, Category


class WebAccessibilityModule(AccessibilityModule):
    """Tests web applications for accessibility issues."""
    
    def __init__(self, config: dict | None = None) -> None:
        super().__init__(config)
        self.browser = None
        self.context = None
        self.playwright = None
    
    @property
    def name(self) -> str:
        return "web_accessibility"
    
    async def run(self, target: str) -> List[AccessibilityIssue]:
        """Run web accessibility tests using Playwright and axe-core."""
        issues: List[AccessibilityIssue] = []
        
        # Handle file paths
        if os.path.exists(target):
            target = f'file:///{os.path.abspath(target).replace(os.sep, "/")}'
        # Add https:// if no protocol specified
        elif not target.startswith(('http://', 'https://', 'file://')):
            target = f'https://{target}'
        
        self.playwright = await async_playwright().start()
        self.browser = await self.playwright.chromium.launch(
            headless=self.config.get("headless", True)
        )
        self.context = await self.browser.new_context()
        page = await self.context.new_page()
        
        try:
            await page.goto(target, wait_until="networkidle")
            
            # Inject axe-core
            await self._inject_axe(page)
            
            # Run axe analysis
            axe_results = await page.evaluate("() => axe.run()")
            
            # Convert axe results to our format
            issues.extend(self._parse_axe_results(axe_results))
            
            # Additional checks
            issues.extend(await self._check_keyboard_navigation(page))
            
        finally:
            await page.close()
        
        return issues
    
    async def _inject_axe(self, page: Page) -> None:
        """Inject axe-core library into the page."""
        # Load axe-core from resources
        axe_path = Path(__file__).parent.parent / "resources" / "axe-core.js"
        axe_source = axe_path.read_text(encoding="utf-8")
        await page.evaluate(axe_source)
    
    def _parse_axe_results(self, axe_results: dict) -> List[AccessibilityIssue]:
        """Parse axe-core results into AccessibilityIssue objects."""
        issues: List[AccessibilityIssue] = []
        
        for violation in axe_results.get("violations", []):
            severity = self._map_severity(violation.get("impact", "moderate"))
            
            for node in violation.get("nodes", []):
                issue = AccessibilityIssue(
                    rule_id=violation["id"],
                    category=Category.WCAG_AA,
                    severity=severity,
                    description=violation.get("help", ""),
                    wcag_reference=violation.get("helpUrl"),
                    element=node.get("html"),
                    selector=str(node.get("target", [])),
                    recommendation=violation.get("description", "")
                )
                issues.append(issue)
        
        return issues
    
    def _map_severity(self, impact: str) -> Severity:
        """Map axe impact levels to our severity enum."""
        mapping = {
            "critical": Severity.CRITICAL,
            "serious": Severity.SERIOUS,
            "moderate": Severity.MODERATE,
            "minor": Severity.MINOR,
        }
        return mapping.get(impact.lower(), Severity.MODERATE)
    
    async def _check_keyboard_navigation(self, page: Page) -> List[AccessibilityIssue]:
        """Check for keyboard navigation issues."""
        issues: List[AccessibilityIssue] = []
        
        # Check for keyboard traps
        focusable = await page.evaluate("""
            () => {
                const elements = Array.from(document.querySelectorAll(
                    'a, button, input, select, textarea, [tabindex]:not([tabindex="-1"])'
                ));
                return elements.length;
            }
        """)
        
        if focusable == 0:
            issues.append(AccessibilityIssue(
                rule_id="keyboard-focusable",
                category=Category.KEYBOARD,
                severity=Severity.SERIOUS,
                description="No keyboard-focusable elements found on page",
                wcag_reference="WCAG 2.1.1",
                recommendation="Ensure interactive elements are keyboard accessible"
            ))
        
        return issues
    
    def cleanup(self) -> None:
        """Cleanup browser resources."""
        import asyncio
        try:
            loop = asyncio.get_event_loop()
            if self.context:
                loop.create_task(self.context.close())
            if self.browser:
                loop.create_task(self.browser.close())
            if self.playwright:
                loop.create_task(self.playwright.stop())
        except:
            pass
