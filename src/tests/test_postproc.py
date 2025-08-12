"""Tests for postproc module."""

import unittest

from codequality.postproc import (
    consolidate_pr_comments,
    deduplicate_findings_by_rule,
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


class TestDeduplicateFindingsByRule(unittest.TestCase):
    """Test cases for the deduplicate_findings_by_rule function."""

    def test_empty_input(self):
        """Test that empty input returns empty list."""
        result = deduplicate_findings_by_rule([])
        self.assertEqual(result, [])

    def test_no_duplicates(self):
        """Test that findings with different rule IDs are all kept."""
        findings = [
            {'id': 'rule1', 'startLine': 1, 'message': 'Issue 1', 'priority': 3},
            {'id': 'rule2', 'startLine': 2, 'message': 'Issue 2', 'priority': 5},
            {'id': 'rule3', 'startLine': 3, 'message': 'Issue 3', 'priority': 7}
        ]
        result = deduplicate_findings_by_rule(findings)

        self.assertEqual(len(result), 3)
        rule_ids = [f['id'] for f in result]
        self.assertEqual(rule_ids, ['rule1', 'rule2', 'rule3'])

    def test_high_priority_always_kept(self):
        """Test that high priority findings are always kept regardless of rule ID duplicates."""
        findings = [
            {'id': 'rule1', 'startLine': 1, 'message': 'High priority first', 'priority': 8},
            {'id': 'rule2', 'startLine': 2, 'message': 'Low priority', 'priority': 5},
            {'id': 'rule1', 'startLine': 3, 'message': 'High priority second', 'priority': 8},
            {'id': 'rule1', 'startLine': 4, 'message': 'High priority third', 'priority': 8}
        ]
        result = deduplicate_findings_by_rule(findings)

        # Should keep all 4 findings - 3 high priority rule1 + 1 low priority rule2
        self.assertEqual(len(result), 4)

        # Check that all high priority rule1 findings were kept
        rule1_findings = [f for f in result if f['id'] == 'rule1']
        self.assertEqual(len(rule1_findings), 3)

        # Check priorities are consistent for rule1
        for finding in rule1_findings:
            self.assertEqual(finding['priority'], 8)

    def test_low_priority_deduplicated(self):
        """Test that low priority findings with same rule ID are deduplicated."""
        findings = [
            {'id': 'rule1', 'startLine': 1, 'message': 'Low priority first', 'priority': 5},
            {'id': 'rule2', 'startLine': 2, 'message': 'Different rule', 'priority': 3},
            {'id': 'rule1', 'startLine': 3, 'message': 'Low priority second', 'priority': 5},
            {'id': 'rule1', 'startLine': 4, 'message': 'Low priority third', 'priority': 5}
        ]
        result = deduplicate_findings_by_rule(findings)

        # Should keep 2 findings - first occurrence of rule1 + rule2
        self.assertEqual(len(result), 2)

        # Check rule1 - should only have first occurrence
        rule1_findings = [f for f in result if f['id'] == 'rule1']
        self.assertEqual(len(rule1_findings), 1)
        self.assertEqual(rule1_findings[0]['startLine'], 1)
        self.assertEqual(rule1_findings[0]['message'], 'Low priority first')

        # Check rule2 - should be kept
        rule2_findings = [f for f in result if f['id'] == 'rule2']
        self.assertEqual(len(rule2_findings), 1)

    def test_custom_priority_threshold(self):
        """Test custom priority threshold parameter."""
        findings = [
            {'id': 'rule1', 'startLine': 1, 'message': 'Low priority first', 'priority': 5},
            {'id': 'rule1', 'startLine': 2, 'message': 'Low priority second', 'priority': 5},
            {'id': 'rule2', 'startLine': 3, 'message': 'High priority', 'priority': 6}
        ]

        # With threshold=6, priority 6 is high, priority 5 is low
        result = deduplicate_findings_by_rule(findings, priority_threshold=6)

        # Should keep 2 findings - first occurrence of rule1 + rule2 (high priority)
        self.assertEqual(len(result), 2)

        # Check that rule1 was deduplicated (only first occurrence kept)
        rule1_findings = [f for f in result if f['id'] == 'rule1']
        self.assertEqual(len(rule1_findings), 1)
        self.assertEqual(rule1_findings[0]['startLine'], 1)

        # Check that rule2 (high priority) was kept
        rule2_findings = [f for f in result if f['id'] == 'rule2']
        self.assertEqual(len(rule2_findings), 1)

    def test_single_finding(self):
        """Test that single finding is returned unchanged."""
        findings = [{'id': 'rule1', 'startLine': 5, 'message': 'Single issue', 'priority': 3}]
        result = deduplicate_findings_by_rule(findings)

        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]['id'], 'rule1')
        self.assertEqual(result[0]['startLine'], 5)
        self.assertEqual(result[0]['message'], 'Single issue')

    def test_preserves_other_attributes(self):
        """Test that other finding attributes are preserved."""
        findings = [
            {
                'id': 'rule1',
                'startLine': 1,
                'message': 'First issue',
                'priority': 5,
                'severity': 'warning',
                'category': 'style'
            },
            {
                'id': 'rule1',
                'startLine': 2,
                'message': 'Second issue',
                'priority': 5,
                'severity': 'error',
                'category': 'logic'
            }
        ]
        result = deduplicate_findings_by_rule(findings)

        self.assertEqual(len(result), 1)
        kept_finding = result[0]

        # Should preserve all attributes from first occurrence
        self.assertEqual(kept_finding['id'], 'rule1')
        self.assertEqual(kept_finding['startLine'], 1)
        self.assertEqual(kept_finding['message'], 'First issue')
        self.assertEqual(kept_finding['priority'], 5)
        self.assertEqual(kept_finding['severity'], 'warning')
        self.assertEqual(kept_finding['category'], 'style')
