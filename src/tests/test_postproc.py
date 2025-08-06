"""Tests for postproc module."""

import unittest

from codequality.postproc import (
    consolidate_pr_comments,
    _get_finding_priority,
)


class TestConsolidatePRComments(unittest.TestCase):
    """Test cases for the consolidate_pr_comments function."""

    def test_empty_input(self):
        """Test that empty input returns empty list."""
        result = consolidate_pr_comments([])
        self.assertEqual(result, [])

    def test_single_finding(self):
        """Test that single finding is returned unchanged."""
        findings = [{'startLine': 5, 'priority': 7, 'message': 'Single issue', 'id': 'rule1'}]
        result = consolidate_pr_comments(findings)

        assert len(result) == 1
        assert result[0]['startLine'] == 5
        assert result[0]['message'] == 'Single issue'

    def test_all_low_priority_middle_strategy(self):
        """Test that all low priority findings use middle line strategy."""
        findings = [
            {'startLine': 2, 'priority': 3, 'message': 'Issue on line 2', 'id': 'rule1'},
            {'startLine': 4, 'priority': 3, 'message': 'Issue on line 4', 'id': 'rule2'},
            {'startLine': 7, 'priority': 3, 'message': 'Issue on line 7', 'id': 'rule3'}
        ]
        result = consolidate_pr_comments(findings)

        assert len(result) == 1
        assert result[0]['startLine'] == 4  # Middle line of [2, 4, 7]

    def test_single_high_priority_wins(self):
        """Test that single high priority finding is kept."""
        findings = [
            {'startLine': 10, 'priority': 6, 'message': 'Low priority issue', 'id': 'rule1'},
            {'startLine': 12, 'priority': 4, 'message': 'Another low priority', 'id': 'rule2'},
            {'startLine': 15, 'priority': 8, 'message': 'High priority issue', 'id': 'rule3'}
        ]
        result = consolidate_pr_comments(findings)

        assert len(result) == 1
        assert result[0]['startLine'] == 15  # High priority line
        assert result[0]['priority'] == 8

    def test_multiple_equal_high_priorities_middle_strategy(self):
        """Test that multiple equal high priorities use middle strategy."""
        findings = [
            {'startLine': 1, 'priority': 2, 'message': 'Low priority', 'id': 'rule1'},
            {'startLine': 3, 'priority': 9, 'message': 'High priority A', 'id': 'rule2'},
            {'startLine': 5, 'priority': 6, 'message': 'Medium priority', 'id': 'rule3'},
            {'startLine': 7, 'priority': 9, 'message': 'High priority B', 'id': 'rule4'}
        ]
        result = consolidate_pr_comments(findings)

        assert len(result) == 1
        assert result[0]['startLine'] == 7  # Middle of high priority lines [3, 7]

    def test_complex_mixed_priorities(self):
        """Test complex scenario with mixed priorities."""
        findings = [
            {'startLine': 2, 'priority': 5, 'message': 'Medium issue', 'id': 'rule1'},
            {'startLine': 4, 'priority': 9, 'message': 'High priority A', 'id': 'rule2'},
            {'startLine': 6, 'priority': 7, 'message': 'Low priority', 'id': 'rule3'},
            {'startLine': 8, 'priority': 9, 'message': 'High priority B', 'id': 'rule4'},
            {'startLine': 10, 'priority': 9, 'message': 'High priority C', 'id': 'rule5'}
        ]
        result = consolidate_pr_comments(findings)

        assert len(result) == 1
        assert result[0]['startLine'] == 8  # Middle of highest priority lines [4, 8, 10]

    def test_separate_groups(self):
        """Test that separate groups (gap > max_gap) are handled independently."""
        findings = [
            {'startLine': 3, 'priority': 5, 'message': 'Group 1 issue A', 'id': 'rule1'},
            {'startLine': 5, 'priority': 6, 'message': 'Group 1 issue B', 'id': 'rule2'},
            {'startLine': 6, 'priority': 7, 'message': 'Group 1 issue C', 'id': 'rule3'},
            {'startLine': 12, 'priority': 4, 'message': 'Group 2 issue', 'id': 'rule4'}  # Gap > 3 lines
        ]
        result = consolidate_pr_comments(findings)
        kept_lines = [f['startLine'] for f in result]

        assert len(result) == 2
        assert 5 in kept_lines  # Middle of group [3, 5, 6]
        assert 12 in kept_lines  # Single item in group 2

    def test_no_text_consolidation(self):
        """Test that only the selected finding's text is kept, no text consolidation."""
        findings = [
            {'startLine': 2, 'priority': 3, 'message': 'Issue A', 'id': 'rule1'},
            {'startLine': 4, 'priority': 3, 'message': 'Issue B', 'id': 'rule2'},
            {'startLine': 7, 'priority': 3, 'message': 'Issue C', 'id': 'rule3'}
        ]
        result = consolidate_pr_comments(findings)

        assert len(result) == 1
        assert result[0]['startLine'] == 4  # Middle line

        # Should only have the reason from the kept finding
        assert result[0]['message'] == 'Issue B'
        assert result[0]['id'] == 'rule2'

    def test_custom_max_gap(self):
        """Test custom max_gap parameter."""
        findings = [
            {'startLine': 1, 'priority': 5, 'message': 'Issue A', 'id': 'rule1'},
            {'startLine': 3, 'priority': 5, 'message': 'Issue B', 'id': 'rule2'},  # Gap of 2
            {'startLine': 6, 'priority': 5, 'message': 'Issue C', 'id': 'rule3'}   # Gap of 3
        ]

        # With max_gap=2, should have 2 groups: [1,3] and [6]
        result = consolidate_pr_comments(findings, max_gap=2)
        assert len(result) == 2

        # With max_gap=5, should have 1 group: [1,3,6]
        result = consolidate_pr_comments(findings, max_gap=5)
        assert len(result) == 1

    def test_custom_priority_threshold(self):
        """Test custom priority_threshold parameter."""
        findings = [
            {'startLine': 2, 'priority': 6, 'message': 'Medium priority A', 'id': 'rule1'},
            {'startLine': 4, 'priority': 7, 'message': 'Medium priority B', 'id': 'rule2'},
        ]

        # With threshold=8, both are low priority, should use middle strategy
        result = consolidate_pr_comments(findings, priority_threshold=8)
        assert len(result) == 1
        assert result[0]['startLine'] == 4  # Higher priority wins when both < threshold

        # With threshold=6, priority 7 is high priority
        result = consolidate_pr_comments(findings, priority_threshold=6)
        assert len(result) == 1
        assert result[0]['startLine'] == 4  # High priority line wins

    def test_different_strategies(self):
        """Test different keep_line_strategy options."""
        findings = [
            {'startLine': 2, 'priority': 3, 'message': 'First', 'id': 'rule1'},
            {'startLine': 4, 'priority': 3, 'message': 'Middle', 'id': 'rule2'},
            {'startLine': 6, 'priority': 3, 'message': 'Last', 'id': 'rule3'}
        ]

        # Test first strategy
        result = consolidate_pr_comments(findings, keep_line_strategy="first")
        assert result[0]['startLine'] == 2

        # Test middle strategy (default)
        result = consolidate_pr_comments(findings, keep_line_strategy="middle")
        assert result[0]['startLine'] == 4

        # Test last strategy
        result = consolidate_pr_comments(findings, keep_line_strategy="last")
        assert result[0]['startLine'] == 6

    def test_preserves_other_finding_attributes(self):
        """Test that other finding attributes are preserved."""
        findings = [
            {
                'startLine': 2,
                'priority': 3,
                'message': 'Issue A',
                'id': 'rule1',
                'severity': 'warning',
                'category': 'style'
            },
            {
                'startLine': 4,
                'priority': 3,
                'message': 'Issue B',
                'id': 'rule2',
                'severity': 'error',
                'category': 'logic'
            }
        ]
        result = consolidate_pr_comments(findings)

        assert len(result) == 1
        kept_finding = result[0]

        # Should preserve attributes from the kept finding
        assert 'severity' in kept_finding
        assert 'category' in kept_finding
        assert 'id' in kept_finding


class TestGetFindingPriority(unittest.TestCase):
    """Test cases for the _get_finding_priority helper function."""

    def test_has_priority(self):
        """Test finding with priority field."""
        finding = {'priority': 7}
        self.assertEqual(_get_finding_priority(finding), 7)

    def test_missing_priority(self):
        """Test finding without priority field defaults to 1."""
        finding = {'message': 'Some issue'}
        self.assertEqual(_get_finding_priority(finding), 1)

    def test_none_priority(self):
        """Test finding with None priority defaults to 1."""
        finding = {'priority': None}
        self.assertEqual(_get_finding_priority(finding), 1)
