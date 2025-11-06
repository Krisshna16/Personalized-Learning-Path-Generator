"""
Simple test script to verify the Learning Path Generator works.
This uses mock responses to test without API calls.
"""

from agents.planner import WeeklyModule
from agents.executor import LearningResource
from agents.aggregator import CompleteLearningPlan


def test_data_structures():
    """Test that our data structures work correctly."""
    
    print("Testing data structures...")
    
    # Test WeeklyModule
    module = WeeklyModule(
        week_number=1,
        title="Introduction to Python",
        description="Learn Python basics",
        learning_objectives=["Variables", "Functions", "Loops"],
        estimated_hours=10,
        milestone="Complete first Python program"
    )
    
    assert module.week_number == 1
    assert len(module.learning_objectives) == 3
    print("✓ WeeklyModule works")
    
    # Test LearningResource
    resource = LearningResource(
        type="video",
        title="Python Tutorial",
        description="Comprehensive Python course",
        url="https://example.com/python",
        difficulty="beginner"
    )
    
    assert resource.type == "video"
    assert resource.difficulty == "beginner"
    print("✓ LearningResource works")
    
    # Test CompleteLearningPlan
    weekly_data = [{
        'week_number': 1,
        'title': 'Week 1',
        'description': 'Test week',
        'learning_objectives': ['Obj 1'],
        'estimated_hours': 10,
        'milestone': 'Test milestone',
        'resources': [],
        'practice_exercise': 'Test exercise'
    }]
    
    plan = CompleteLearningPlan(
        topic="Python",
        skill_level="beginner",
        total_estimated_hours=40,
        weeks=weekly_data,
        summary="Test summary",
        tips=["Tip 1", "Tip 2"]
    )
    
    assert plan.topic == "Python"
    assert plan.total_estimated_hours == 40
    assert len(plan.tips) == 2
    print("✓ CompleteLearningPlan works")
    
    print("\n✅ All data structure tests passed!")


def test_orchestrator_structure():
    """Test that the orchestrator is properly structured."""
    
    print("\nTesting orchestrator structure...")
    
    from orchestrator import LearningPathOrchestrator
    
    # Create orchestrator without LMs (won't work for real generation)
    orchestrator = LearningPathOrchestrator()
    
    assert hasattr(orchestrator, 'planner')
    assert hasattr(orchestrator, 'executor')
    assert hasattr(orchestrator, 'aggregator')
    print("✓ Orchestrator has all required agents")
    
    print("\n✅ Orchestrator structure test passed!")


def print_example_plan():
    """Print an example of what the output looks like."""
    
    print("\n" + "="*60)
    print("EXAMPLE OUTPUT (what you'll see with real API calls)")
    print("="*60 + "\n")
    
    example = """
╭─────────────────────────────────────────────────╮
│ 📚 MACHINE LEARNING - BEGINNER LEVEL            │
│ Total Time: 40 hours over 4 weeks               │
╰─────────────────────────────────────────────────╯

┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃ 📝 Overview                                    ┃
┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛
This comprehensive 4-week plan will take you from 
ML basics to building your first models.

━━━ Week 1: Introduction to ML Fundamentals ━━━
Learn the core concepts and mathematics behind ML

🎯 Learning Objectives:
  • Understand what machine learning is
  • Learn basic statistics and linear algebra
  • Explore different types of ML algorithms

📚 Resources
┏━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃ Type       ┃ Title                        ┃
┡━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┩
│ VIDEO      │ ML Crash Course by Google    │
│ ARTICLE    │ Introduction to ML Concepts  │
│ TUTORIAL   │ Python for ML Beginners      │
│ QUIZ       │ ML Fundamentals Assessment   │
└────────────┴──────────────────────────────┘

💪 Practice Exercise:
  Implement a simple linear regression from scratch

🏆 Milestone: Understand ML workflow and terminology
⏱️  Estimated time: 10 hours

[... Weeks 2-4 ...]

┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃ ✨ Tips for Success                           ┃
┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛
💡 Practice coding daily, even if just 30 minutes
💡 Join ML communities for support and motivation
💡 Build projects alongside learning theory
💡 Don't rush - understanding > speed
"""
    
    print(example)


if __name__ == "__main__":
    print("🧪 Running Learning Path Generator Tests\n")
    
    test_data_structures()
    test_orchestrator_structure()
    print_example_plan()
    
    print("\n" + "="*60)
    print("✅ ALL TESTS PASSED!")
    print("="*60)
    print("\nNext steps:")
    print("1. Add your API key to .env file")
    print("2. Run: python main.py")
    print("3. Follow the prompts to generate your first learning plan!")
