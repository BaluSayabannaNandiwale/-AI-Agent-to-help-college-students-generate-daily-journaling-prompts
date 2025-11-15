"""
Test script for the Study Schedule AI Agent
Demonstrates various test cases and edge cases
"""

from study_schedule_agent import StudyScheduleAgent
from datetime import datetime, timedelta


def test_normal_input():
    """Test 1: Normal input with complete information"""
    print("\n" + "="*80)
    print("TEST 1: Normal Input")
    print("="*80)
    
    agent = StudyScheduleAgent()
    input_text = "I have a math exam on March 15th and history on March 20th. I can study 3 hours per day. I'm weak in math."
    
    print(f"\nInput: {input_text}\n")
    result = agent.process(input_text)
    print(result)


def test_vague_input():
    """Test 2: Vague input - should ask for clarification"""
    print("\n" + "="*80)
    print("TEST 2: Vague Input")
    print("="*80)
    
    agent = StudyScheduleAgent()
    input_text = "I need help studying."
    
    print(f"\nInput: {input_text}\n")
    result = agent.process(input_text)
    print(result)


def test_edge_case_multiple_exams():
    """Test 3: Edge case - multiple exams"""
    print("\n" + "="*80)
    print("TEST 3: Multiple Exams (Edge Case)")
    print("="*80)
    
    agent = StudyScheduleAgent()
    input_text = "I have math, physics, chemistry, and biology exams. I can study 6 hours per day. I'm weak in math and physics."
    
    print(f"\nInput: {input_text}\n")
    result = agent.process(input_text)
    print(result)


def test_empty_input():
    """Test 4: Empty input - should handle gracefully"""
    print("\n" + "="*80)
    print("TEST 4: Empty Input")
    print("="*80)
    
    agent = StudyScheduleAgent()
    input_text = ""
    
    print(f"\nInput: (empty)\n")
    result = agent.process(input_text)
    print(result)


def test_schedule_revision():
    """Test 5: Schedule revision - updating hours"""
    print("\n" + "="*80)
    print("TEST 5: Schedule Revision")
    print("="*80)
    
    agent = StudyScheduleAgent()
    
    # First input
    input1 = "I have a math exam. I can study 3 hours per day. I'm weak in math."
    print(f"\nFirst Input: {input1}\n")
    result1 = agent.process(input1)
    print(result1[:500] + "...\n")  # Show first part
    
    # Revision
    input2 = "Actually, I can study 4 hours per day instead."
    print(f"\nRevision Input: {input2}\n")
    result2 = agent.process(input2)
    print(result2[:500] + "...\n")  # Show first part


def run_all_tests():
    """Run all test cases"""
    print("\n" + "="*80)
    print("AI STUDY SCHEDULE AGENT - TEST SUITE")
    print("="*80)
    
    test_normal_input()
    test_vague_input()
    test_edge_case_multiple_exams()
    test_empty_input()
    test_schedule_revision()
    
    print("\n" + "="*80)
    print("ALL TESTS COMPLETED")
    print("="*80)


if __name__ == "__main__":
    run_all_tests()

