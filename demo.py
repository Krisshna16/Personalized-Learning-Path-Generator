"""
Demo script showing programmatic usage of the Learning Path Generator.
This is useful for integrating into other applications.
"""

import os
from dotenv import load_dotenv
import dspy
from orchestrator import LearningPathOrchestrator

# Load environment variables
load_dotenv()


def simple_demo():
    """
    Simplest possible usage - generate a learning plan.
    """
    print("=" * 60)
    print("DEMO 1: Simple Learning Plan Generation")
    print("=" * 60)
    print()
    
    # Check for API key
    if not os.getenv("OPENROUTER_API_KEY") and not os.getenv("OPENAI_API_KEY"):
        print("⚠️  No API key found. Please set OPENROUTER_API_KEY or OPENAI_API_KEY in .env")
        print("This demo will show the structure without making actual API calls.")
        return
    
    # Setup language model
    if os.getenv("OPENROUTER_API_KEY"):
        lm = dspy.LM(
            "openrouter/openai/gpt-4o-mini",
            api_key=os.getenv("OPENROUTER_API_KEY"),
            temperature=0.7
        )
    else:
        lm = dspy.LM(
            "openai/gpt-4o-mini",
            api_key=os.getenv("OPENAI_API_KEY"),
            temperature=0.7
        )
    
    # Create orchestrator
    orchestrator = LearningPathOrchestrator(
        planner_lm=lm,
        executor_lm=lm,
        aggregator_lm=lm
    )
    
    # Generate plan
    print("Generating learning plan for: Python Programming (Beginner)")
    print()
    
    plan = orchestrator.generate_learning_plan(
        topic="Python Programming",
        skill_level="beginner"
    )
    
    # Display results
    print("\n" + "=" * 60)
    print("RESULTS")
    print("=" * 60)
    print(f"\nTopic: {plan.topic}")
    print(f"Level: {plan.skill_level}")
    print(f"Total Hours: {plan.total_estimated_hours}")
    print(f"\nSummary: {plan.summary}")
    print(f"\nWeeks: {len(plan.weeks)}")
    
    for week in plan.weeks:
        print(f"\n  Week {week['week_number']}: {week['title']}")
        print(f"    Resources: {len(week['resources'])}")
        print(f"    Hours: {week['estimated_hours']}")


def custom_models_demo():
    """
    Demo showing how to use different models for different agents.
    """
    print("\n" + "=" * 60)
    print("DEMO 2: Custom Models per Agent")
    print("=" * 60)
    print()
    
    if not os.getenv("OPENROUTER_API_KEY"):
        print("⚠️  This demo requires OPENROUTER_API_KEY")
        return
    
    # Use different models for different agents
    planner_lm = dspy.LM(
        "openrouter/openai/gpt-4o-mini",  # Fast for planning
        api_key=os.getenv("OPENROUTER_API_KEY"),
        temperature=0.8  # More creative
    )
    
    executor_lm = dspy.LM(
        "openrouter/google/gemini-2.0-flash-exp:free",  # Free model for resources
        api_key=os.getenv("OPENROUTER_API_KEY"),
        temperature=0.6
    )
    
    aggregator_lm = dspy.LM(
        "openrouter/openai/gpt-4o-mini",  # Consistent synthesis
        api_key=os.getenv("OPENROUTER_API_KEY"),
        temperature=0.4  # More focused
    )
    
    orchestrator = LearningPathOrchestrator(
        planner_lm=planner_lm,
        executor_lm=executor_lm,
        aggregator_lm=aggregator_lm
    )
    
    print("Using custom models:")
    print("  Planner: GPT-4o-mini (temp: 0.8)")
    print("  Executor: Gemini Flash (temp: 0.6)")
    print("  Aggregator: GPT-4o-mini (temp: 0.4)")
    print()
    
    plan = orchestrator.generate_learning_plan(
        topic="Web Development",
        skill_level="intermediate"
    )
    
    print(f"\n✓ Generated plan: {plan.topic} ({plan.skill_level})")


def batch_generation_demo():
    """
    Demo showing how to generate multiple plans efficiently.
    """
    print("\n" + "=" * 60)
    print("DEMO 3: Batch Plan Generation")
    print("=" * 60)
    print()
    
    if not os.getenv("OPENROUTER_API_KEY") and not os.getenv("OPENAI_API_KEY"):
        print("⚠️  This demo requires an API key")
        return
    
    # Setup
    if os.getenv("OPENROUTER_API_KEY"):
        lm = dspy.LM(
            "openrouter/openai/gpt-4o-mini",
            api_key=os.getenv("OPENROUTER_API_KEY"),
            cache=True  # Important for batch processing
        )
    else:
        lm = dspy.LM(
            "openai/gpt-4o-mini",
            api_key=os.getenv("OPENAI_API_KEY"),
            cache=True
        )
    
    orchestrator = LearningPathOrchestrator(
        planner_lm=lm,
        executor_lm=lm,
        aggregator_lm=lm
    )
    
    # Generate multiple plans
    topics = [
        ("Python", "beginner"),
        ("JavaScript", "intermediate"),
        ("Data Science", "beginner")
    ]
    
    plans = []
    for topic, level in topics:
        print(f"Generating: {topic} ({level})...")
        plan = orchestrator.generate_learning_plan(topic=topic, skill_level=level)
        plans.append(plan)
        print(f"  ✓ {plan.total_estimated_hours} hours\n")
    
    print(f"\n✓ Generated {len(plans)} learning plans")


def export_demo():
    """
    Demo showing how to export plan data for other uses.
    """
    print("\n" + "=" * 60)
    print("DEMO 4: Export Plan Data")
    print("=" * 60)
    print()
    
    if not os.getenv("OPENROUTER_API_KEY") and not os.getenv("OPENAI_API_KEY"):
        print("⚠️  This demo requires an API key")
        return
    
    # Setup and generate
    if os.getenv("OPENROUTER_API_KEY"):
        lm = dspy.LM("openrouter/openai/gpt-4o-mini", api_key=os.getenv("OPENROUTER_API_KEY"))
    else:
        lm = dspy.LM("openai/gpt-4o-mini", api_key=os.getenv("OPENAI_API_KEY"))
    
    orchestrator = LearningPathOrchestrator(lm, lm, lm)
    plan = orchestrator.generate_learning_plan("Machine Learning", "beginner")
    
    # Export as JSON
    import json
    plan_dict = plan.dict()
    
    # Save to file
    with open("learning_plan.json", "w") as f:
        json.dump(plan_dict, f, indent=2)
    
    print("✓ Exported to learning_plan.json")
    print(f"  Size: {len(json.dumps(plan_dict))} bytes")
    
    # Export as Markdown
    md_content = f"""# {plan.topic} Learning Plan
    
**Level**: {plan.skill_level}  
**Duration**: 4 weeks ({plan.total_estimated_hours} hours)

## Summary
{plan.summary}

"""
    
    for week in plan.weeks:
        md_content += f"\n## Week {week['week_number']}: {week['title']}\n\n"
        md_content += f"{week['description']}\n\n"
        md_content += "**Learning Objectives:**\n"
        for obj in week['learning_objectives']:
            md_content += f"- {obj}\n"
        md_content += f"\n**Milestone**: {week['milestone']}\n"
        md_content += f"**Time**: {week['estimated_hours']} hours\n"
    
    with open("learning_plan.md", "w") as f:
        f.write(md_content)
    
    print("✓ Exported to learning_plan.md")


if __name__ == "__main__":
    print("\n🎓 Learning Path Generator - Programmatic Usage Demos\n")
    
    # Run demos
    simple_demo()
    
    # Uncomment to run other demos:
    # custom_models_demo()
    # batch_generation_demo()
    # export_demo()
    
    print("\n" + "=" * 60)
    print("✅ Demo Complete!")
    print("=" * 60)
    print("\nTips:")
    print("- Uncomment other demos in demo.py to try them")
    print("- Use plan.dict() to get JSON-serializable data")
    print("- Integrate into your apps by importing LearningPathOrchestrator")
    print()
