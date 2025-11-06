"""
Executor Agent: Fetches and generates learning resources for each week
"""

import dspy
from typing import List, Dict
from pydantic import BaseModel, Field


class LearningResource(BaseModel):
    """Represents a learning resource"""
    type: str  # article, video, tutorial, quiz, book, course
    title: str
    description: str
    url: str = ""
    difficulty: str = "beginner"


class ResourceGenerationSignature(dspy.Signature):
    """Generate learning resources for a specific weekly module."""
    
    week_title: str = dspy.InputField(desc="The title of the weekly module")
    week_description: str = dspy.InputField(desc="Description of what will be learned")
    learning_objectives: str = dspy.InputField(desc="Comma-separated learning objectives")
    skill_level: str = dspy.InputField(desc="Target skill level: beginner, intermediate, or advanced")
    
    resource1_type: str = dspy.OutputField(desc="Type of resource 1 (article/video/tutorial/quiz/book/course)")
    resource1_title: str = dspy.OutputField(desc="Title of resource 1")
    resource1_description: str = dspy.OutputField(desc="Brief description of resource 1")
    resource1_url: str = dspy.OutputField(desc="Suggested URL or search query for resource 1")
    
    resource2_type: str = dspy.OutputField(desc="Type of resource 2")
    resource2_title: str = dspy.OutputField(desc="Title of resource 2")
    resource2_description: str = dspy.OutputField(desc="Brief description of resource 2")
    resource2_url: str = dspy.OutputField(desc="Suggested URL or search query for resource 2")
    
    resource3_type: str = dspy.OutputField(desc="Type of resource 3")
    resource3_title: str = dspy.OutputField(desc="Title of resource 3")
    resource3_description: str = dspy.OutputField(desc="Brief description of resource 3")
    resource3_url: str = dspy.OutputField(desc="Suggested URL or search query for resource 3")
    
    resource4_type: str = dspy.OutputField(desc="Type of resource 4")
    resource4_title: str = dspy.OutputField(desc="Title of resource 4")
    resource4_description: str = dspy.OutputField(desc="Brief description of resource 4")
    resource4_url: str = dspy.OutputField(desc="Suggested URL or search query for resource 4")
    
    practice_exercise: str = dspy.OutputField(desc="A hands-on practice exercise or project for this week")


class ResourceExecutor(dspy.Module):
    """
    Executor Agent: Generates and fetches learning resources for each weekly module.
    
    This agent can be extended to integrate with real APIs (YouTube, Coursera, etc.)
    for actual resource discovery.
    """
    
    def __init__(self, lm: dspy.LM = None):
        super().__init__()
        self.lm = lm
        self.resource_generator = dspy.ChainOfThought(ResourceGenerationSignature)
    
    def forward(self, week_title: str, week_description: str, 
                learning_objectives: List[str], skill_level: str = "beginner") -> Dict:
        """
        Generate learning resources for a weekly module.
        
        Args:
            week_title: Title of the week
            week_description: What will be learned
            learning_objectives: List of learning objectives
            skill_level: Target difficulty level
            
        Returns:
            Dictionary with resources and practice exercise
        """
        objectives_str = ", ".join(learning_objectives)
        
        # Use the configured LM if provided
        if self.lm:
            with dspy.context(lm=self.lm):
                result = self.resource_generator(
                    week_title=week_title,
                    week_description=week_description,
                    learning_objectives=objectives_str,
                    skill_level=skill_level
                )
        else:
            result = self.resource_generator(
                week_title=week_title,
                week_description=week_description,
                learning_objectives=objectives_str,
                skill_level=skill_level
            )
        
        # Parse resources
        resources = []
        for i in range(1, 5):
            prefix = f"resource{i}_"
            resource = LearningResource(
                type=getattr(result, f"{prefix}type", "article"),
                title=getattr(result, f"{prefix}title", ""),
                description=getattr(result, f"{prefix}description", ""),
                url=getattr(result, f"{prefix}url", ""),
                difficulty=skill_level
            )
            resources.append(resource)
        
        return {
            "resources": resources,
            "practice_exercise": getattr(result, "practice_exercise", "")
        }
