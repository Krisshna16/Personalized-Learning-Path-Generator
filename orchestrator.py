import dspy
from typing import Optional
from agents import LearningPlanner, ResourceExecutor, PlanAggregator


class LearningPathOrchestrator:
    def __init__(self, planner_lm=None, executor_lm=None, aggregator_lm=None):
        self.planner = LearningPlanner(lm=planner_lm)
        self.executor = ResourceExecutor(lm=executor_lm)
        self.aggregator = PlanAggregator(lm=aggregator_lm)
    
    def generate_learning_plan(self, topic, skill_level="beginner"):
        print(f"🎯 Generating learning plan for: {topic} ({skill_level})")
        
        weekly_modules = self.planner.forward(topic=topic, skill_level=skill_level)
        print(f"✓ Created {len(weekly_modules)} weekly modules")
        
        weekly_data = []
        for module in weekly_modules:
            
            resources_data = self.executor.forward(
                week_title=module.title,
                week_description=module.description,
                learning_objectives=module.learning_objectives,
                skill_level=skill_level
            )
            
            week_dict = {
                'week_number': module.week_number,
                'title': module.title,
                'description': module.description,
                'learning_objectives': module.learning_objectives,
                'estimated_hours': module.estimated_hours,
                'milestone': module.milestone,
                'resources': [r.dict() for r in resources_data['resources']],
                'practice_exercise': resources_data['practice_exercise']
            }
            weekly_data.append(week_dict)
        
        print("✓ Generated resources for all weeks")
        
        complete_plan = self.aggregator.forward(
            topic=topic,
            skill_level=skill_level,
            weekly_data=weekly_data
        )
        print("✓ Learning plan complete!")
        
        return complete_plan
