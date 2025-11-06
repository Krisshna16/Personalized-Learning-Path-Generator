"""
Planner Agent: Breaks down learning topics into weekly curriculum
"""

import dspy
from typing import List
from pydantic import BaseModel, Field


class WeeklyModule(BaseModel):
    """Represents a weekly learning module"""
    week_number: int
    title: str
    description: str
    learning_objectives: List[str]
    estimated_hours: int
    milestone: str


class LearningPlanSignature(dspy.Signature):
    """Generate a 4-week learning curriculum for a given topic and skill level."""
    
    topic: str = dspy.InputField(desc="The learning topic to create a plan for")
    skill_level: str = dspy.InputField(desc="Current skill level: beginner, intermediate, or advanced")
    
    week1_title: str = dspy.OutputField(desc="Week 1 module title")
    week1_description: str = dspy.OutputField(desc="Week 1 module description")
    week1_objectives: str = dspy.OutputField(desc="Week 1 learning objectives (comma-separated)")
    week1_hours: int = dspy.OutputField(desc="Week 1 estimated study hours")
    week1_milestone: str = dspy.OutputField(desc="Week 1 completion milestone")
    
    week2_title: str = dspy.OutputField(desc="Week 2 module title")
    week2_description: str = dspy.OutputField(desc="Week 2 module description")
    week2_objectives: str = dspy.OutputField(desc="Week 2 learning objectives (comma-separated)")
    week2_hours: int = dspy.OutputField(desc="Week 2 estimated study hours")
    week2_milestone: str = dspy.OutputField(desc="Week 2 completion milestone")
    
    week3_title: str = dspy.OutputField(desc="Week 3 module title")
    week3_description: str = dspy.OutputField(desc="Week 3 module description")
    week3_objectives: str = dspy.OutputField(desc="Week 3 learning objectives (comma-separated)")
    week3_hours: int = dspy.OutputField(desc="Week 3 estimated study hours")
    week3_milestone: str = dspy.OutputField(desc="Week 3 completion milestone")
    
    week4_title: str = dspy.OutputField(desc="Week 4 module title")
    week4_description: str = dspy.OutputField(desc="Week 4 module description")
    week4_objectives: str = dspy.OutputField(desc="Week 4 learning objectives (comma-separated)")
    week4_hours: int = dspy.OutputField(desc="Week 4 estimated study hours")
    week4_milestone: str = dspy.OutputField(desc="Week 4 completion milestone")


class LearningPlanner(dspy.Module):
    """
    Planner Agent: Decomposes a learning topic into a 4-week structured curriculum.
    
    This agent uses Chain-of-Thought reasoning to create a progressive learning path
    that adapts to the user's skill level.
    """
    
    def __init__(self, lm: dspy.LM = None):
        super().__init__()
        self.lm = lm
        self.planner = dspy.ChainOfThought(LearningPlanSignature)
    
    def forward(self, topic: str, skill_level: str = "beginner") -> List[WeeklyModule]:
        """
        Generate a 4-week learning plan.
        
        Args:
            topic: The subject to learn
            skill_level: beginner, intermediate, or advanced
            
        Returns:
            List of 4 WeeklyModule objects
        """
        # Use the configured LM if provided
        if self.lm:
            with dspy.context(lm=self.lm):
                result = self.planner(topic=topic, skill_level=skill_level)
        else:
            result = self.planner(topic=topic, skill_level=skill_level)
        
        # Parse the output into structured WeeklyModule objects
        modules = []
        for week_num in range(1, 5):
            prefix = f"week{week_num}_"
            
            objectives_str = getattr(result, f"{prefix}objectives", "")
            objectives = [obj.strip() for obj in objectives_str.split(",") if obj.strip()]
            
            module = WeeklyModule(
                week_number=week_num,
                title=getattr(result, f"{prefix}title", f"Week {week_num}"),
                description=getattr(result, f"{prefix}description", ""),
                learning_objectives=objectives,
                estimated_hours=getattr(result, f"{prefix}hours", 10),
                milestone=getattr(result, f"{prefix}milestone", "")
            )
            modules.append(module)
        
        return modules
