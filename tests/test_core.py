"""Example test for the IAA framework."""

import pytest
from iaa.core.models import AccessibilityIssue, Severity, Category


def test_accessibility_issue_creation():
    """Test creating an accessibility issue."""
    issue = AccessibilityIssue(
        rule_id="image-alt",
        category=Category.WCAG_AA,
        severity=Severity.CRITICAL,
        description="Images must have alternate text",
        element='<img src="test.jpg">',
        recommendation="Add alt attribute"
    )
    
    assert issue.rule_id == "image-alt"
    assert issue.severity == Severity.CRITICAL
    assert issue.category == Category.WCAG_AA
