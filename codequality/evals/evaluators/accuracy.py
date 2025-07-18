"""Accuracy evaluation metrics for the AI scanner."""

from typing import List, Dict, Any, Tuple
from dataclasses import dataclass

from ..config import config
from ..types import EvaluationResult, AccuracyMetrics, RulePerformance


@dataclass
class MatchedFinding:
    """A finding that was matched between expected and actual."""
    rule_id: str
    line: int
    expected_message: str
    actual_message: str
    confidence: float


class AccuracyEvaluator:
    """Evaluates accuracy metrics like precision, recall, and F1 score."""
    
    def __init__(self, line_tolerance: int = None):
        """Initialize the evaluator.
        
        Args:
            line_tolerance: How many lines difference is acceptable for a match
        """
        self.line_tolerance = line_tolerance or config.evaluator.line_tolerance
    
    def calculate_metrics(self, eval_results: List[EvaluationResult]) -> AccuracyMetrics:
        """Calculate overall accuracy metrics across all evaluation results.
        
        Args:
            eval_results: List of EvalResult objects
            
        Returns:
            Dict with precision, recall, f1_score, and other metrics
        """
        total_tp = 0  # True positives
        total_fp = 0  # False positives  
        total_fn = 0  # False negatives
        
        rule_metrics = {}  # Per-rule metrics
        
        for result in eval_results:
            if not result.success:
                continue
                
            matches, fps, fns = self._match_findings(
                result.expected_findings,
                result.actual_findings
            )
            
            total_tp += len(matches)
            total_fp += len(fps)
            total_fn += len(fns)
            
            # Track per-rule metrics
            for match in matches:
                rule_id = match.rule_id
                if rule_id not in rule_metrics:
                    rule_metrics[rule_id] = {"tp": 0, "fp": 0, "fn": 0}
                rule_metrics[rule_id]["tp"] += 1
            
            for fp in fps:
                rule_id = fp.get("id", "unknown")
                if rule_id not in rule_metrics:
                    rule_metrics[rule_id] = {"tp": 0, "fp": 0, "fn": 0}
                rule_metrics[rule_id]["fp"] += 1
            
            for fn in fns:
                rule_id = fn.get("id", "unknown")
                if rule_id not in rule_metrics:
                    rule_metrics[rule_id] = {"tp": 0, "fp": 0, "fn": 0}
                rule_metrics[rule_id]["fn"] += 1
        
        # Calculate overall metrics
        precision = total_tp / (total_tp + total_fp) if (total_tp + total_fp) > 0 else 0.0
        recall = total_tp / (total_tp + total_fn) if (total_tp + total_fn) > 0 else 0.0
        f1_score = 2 * (precision * recall) / (precision + recall) if (precision + recall) > 0 else 0.0
        
        # Calculate per-rule F1 scores
        rule_f1_scores = {}
        for rule_id, metrics in rule_metrics.items():
            tp, fp, fn = metrics["tp"], metrics["fp"], metrics["fn"]
            p = tp / (tp + fp) if (tp + fp) > 0 else 0.0
            r = tp / (tp + fn) if (tp + fn) > 0 else 0.0
            f1 = 2 * (p * r) / (p + r) if (p + r) > 0 else 0.0
            rule_f1_scores[rule_id] = f1
        
        return {
            "precision": precision,
            "recall": recall,
            "f1_score": f1_score,
            "true_positives": total_tp,
            "false_positives": total_fp,
            "false_negatives": total_fn,
            "rule_f1_scores": rule_f1_scores,
            "num_rules_tested": len(rule_metrics)
        }
    
    def _match_findings(self, expected: List[Dict[str, Any]], 
                       actual: List[Dict[str, Any]]) -> Tuple[List[MatchedFinding], List[Dict], List[Dict]]:
        """Match expected and actual findings.
        
        Returns:
            Tuple of (matches, false_positives, false_negatives)
        """
        matches = []
        false_positives = []
        false_negatives = []
        
        # Convert to sets for easier matching
        expected_set = set()
        for exp in expected:
            expected_set.add((exp["id"], exp["startLine"]))
        
        actual_set = set()
        matched_actual = set()  # Track which actual findings were matched
        
        for act in actual:
            actual_key = (act["id"], act["startLine"])
            actual_set.add(actual_key)
            
            # Try to find a match in expected
            matched = False
            for exp in expected:
                exp_key = (exp["id"], exp["startLine"])
                
                # Check if it's the same rule and within line tolerance
                if (exp["id"] == act["id"] and 
                    abs(exp["startLine"] - act["startLine"]) <= self.line_tolerance):
                    
                    if exp_key not in [m.rule_id + str(m.line) for m in matches]:  # Avoid double matching
                        matches.append(MatchedFinding(
                            rule_id=exp["id"],
                            line=exp["startLine"],
                            expected_message=exp["reason"],
                            actual_message=act["reason"],
                            confidence=exp.get("confidence", 1.0)
                        ))
                        matched_actual.add(actual_key)
                        matched = True
                        break
            
            if not matched:
                false_positives.append(act)
        
        # Find false negatives (expected findings that weren't matched)
        for exp in expected:
            exp_key = (exp["id"], exp["startLine"])
            
            # Check if this expected finding was matched
            found_match = False
            for match in matches:
                if (match.rule_id == exp["id"] and 
                    abs(match.line - exp["startLine"]) <= self.line_tolerance):
                    found_match = True
                    break
            
            if not found_match:
                false_negatives.append(exp)
        
        return matches, false_positives, false_negatives
    
    def analyze_rule_performance(self, eval_results: List[EvaluationResult]) -> Dict[str, RulePerformance]:
        """Analyze performance metrics for each rule individually."""
        rule_performance = {}
        
        for result in eval_results:
            if not result.success:
                continue
            
            matches, fps, fns = self._match_findings(
                result.expected_findings,
                result.actual_findings
            )
            
            # Group by rule
            rules_in_test = set()
            
            # Add rules from matches
            for match in matches:
                rules_in_test.add(match.rule_id)
            
            # Add rules from FPs and FNs
            for fp in fps:
                rules_in_test.add(fp.get("id", "unknown"))
            for fn in fns:
                rules_in_test.add(fn.get("id", "unknown"))
            
            # Update rule performance
            for rule_id in rules_in_test:
                if rule_id not in rule_performance:
                    rule_performance[rule_id] = {
                        "test_cases": 0,
                        "true_positives": 0,
                        "false_positives": 0,
                        "false_negatives": 0,
                        "total_expected": 0,
                        "total_found": 0
                    }
                
                rule_performance[rule_id]["test_cases"] += 1
                
                # Count TPs, FPs, FNs for this rule
                rule_tps = len([m for m in matches if m.rule_id == rule_id])
                rule_fps = len([fp for fp in fps if fp.get("id") == rule_id])
                rule_fns = len([fn for fn in fns if fn.get("id") == rule_id])
                
                rule_performance[rule_id]["true_positives"] += rule_tps
                rule_performance[rule_id]["false_positives"] += rule_fps
                rule_performance[rule_id]["false_negatives"] += rule_fns
                
                # Count expected and found for this rule in this test
                rule_expected = len([exp for exp in result.expected_findings if exp["id"] == rule_id])
                rule_found = len([act for act in result.actual_findings if act["id"] == rule_id])
                
                rule_performance[rule_id]["total_expected"] += rule_expected
                rule_performance[rule_id]["total_found"] += rule_found
        
        # Calculate metrics for each rule
        for rule_id, stats in rule_performance.items():
            tp, fp, fn = stats["true_positives"], stats["false_positives"], stats["false_negatives"]
            
            precision = tp / (tp + fp) if (tp + fp) > 0 else 0.0
            recall = tp / (tp + fn) if (tp + fn) > 0 else 0.0
            f1_score = 2 * (precision * recall) / (precision + recall) if (precision + recall) > 0 else 0.0
            
            stats["precision"] = precision
            stats["recall"] = recall
            stats["f1_score"] = f1_score
        
        return rule_performance 