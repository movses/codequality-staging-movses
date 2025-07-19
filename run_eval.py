#!/usr/bin/env python3
"""Run evaluation on the high quality unified dataset."""

from codequality.evals.runner import EvalRunner
import time
import sys

def main():
    dataset_name = sys.argv[1] if len(sys.argv) > 1 else 'dataset'
    
    print(f'🚀 Starting evaluation for dataset: {dataset_name}')
    print('⏱️  This will take approximately 10-15 minutes for 30 test cases')
    print('📊 Each test case evaluates all 12 rules (360 total evaluations)')
    print('-' * 60)
    
    start_time = time.time()
    
    try:
        # Create and run evaluation
        runner = EvalRunner()
        summary = runner.run_evaluation(dataset_name)
        
        # Calculate timing
        elapsed = time.time() - start_time
        
        print('\n' + '=' * 60)
        print(f'✅ Evaluation completed in {elapsed/60:.1f} minutes')
        print(f'📊 Overall Results: {summary.correct}/{summary.total_tests} correct ({summary.success_rate:.1%})')
        print(f'📁 Detailed results saved to: eval_results/')
        print('=' * 60)
        
    except KeyboardInterrupt:
        print('\n⚠️  Evaluation interrupted by user')
        elapsed = time.time() - start_time
        print(f'⏱️  Ran for {elapsed/60:.1f} minutes before interruption')
    except Exception as e:
        print(f'\n❌ Error during evaluation: {e}')
        import traceback
        traceback.print_exc()

if __name__ == '__main__':
    main()