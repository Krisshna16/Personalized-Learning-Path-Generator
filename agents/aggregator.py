"""
Aggregator Agent: Combines weekly modules and resources into a cohesive learning plan
"""

import dspy
from typing import List, Dict, Any
from pydantic import BaseModel


class CompleteLearningPlan(BaseModel):
    """Complete 4-week learning plan with all details"""
    topic: str
    skill_level: str
    total_estimated_hours: int
    weeks: List[Dict[str, Any]]
    summary: str
    tips: List[str]


class PlanSynthesisSignature(dspy.Signature):
    """Synthesize a complete learning plan from weekly modules and resources."""
    
    topic: str = dspy.InputField(desc="The learning topic")
    skill_level: str = dspy.InputField(desc="Target skill level")
    plan_overview: str = dspy.InputField(desc="Overview of all 4 weeks with resources")
    
    summary: str = dspy.OutputField(desc="Executive summary of the learning plan (2-3 sentences)")
    tip1: str = dspy.OutputField(desc="Study tip 1 for success")
    tip2: str = dspy.OutputField(desc="Study tip 2 for success")
    tip3: str = dspy.OutputField(desc="Study tip 3 for success")
    final_advice: str = dspy.OutputField(desc="Final motivational advice for the learner")


class PlanAggregator(dspy.Module):
    """
    Aggregator Agent: Synthesizes weekly modules and resources into a complete,
    cohesive learning plan with additional guidance.
    """
    
    def __init__(self, lm: dspy.LM = None):
        super().__init__()
        self.lm = lm
        self.synthesizer = dspy.ChainOfThought(PlanSynthesisSignature)
    
    def forward(self, topic: str, skill_level: str, 
                weekly_data: List[Dict[str, Any]]) -> CompleteLearningPlan:
        """
        Aggregate all weekly modules and resources into a complete plan.
        
        Args:
            topic: The learning topic
            skill_level: Target skill level
            weekly_data: List of dicts containing week info and resources
            
        Returns:
            CompleteLearningPlan object with all details
        """
        # Create overview text for the synthesizer
        overview_parts = []
        total_hours = 0
        
        for week_data in weekly_data:
            week_num = week_data['week_number']
            title = week_data['title']
            description = week_data['description']
            hours = week_data['estimated_hours']
            total_hours += hours
            
            resources_summary = f"{len(week_data.get('resources', []))} resources"
            overview_parts.append(
                f"Week {week_num}: {title} - {description} "
                f"({hours}h, {resources_summary})"
            )
        
        plan_overview = "\n".join(overview_parts)
        
        # Use the configured LM if provided
        if self.lm:
            with dspy.context(lm=self.lm):
                result = self.synthesizer(
                    topic=topic,
                    skill_level=skill_level,
                    plan_overview=plan_overview
                )
        else:
            result = self.synthesizer(
                topic=topic,
                skill_level=skill_level,
                plan_overview=plan_overview
            )
        
        # Collect tips
        tips = [
            getattr(result, "tip1", ""),
            getattr(result, "tip2", ""),
            getattr(result, "tip3", ""),
        ]
        tips = [tip for tip in tips if tip]
        
        # Add final advice to tips
        final_advice = getattr(result, "final_advice", "")
        if final_advice:
            tips.append(final_advice)
        
        # Create complete plan
        plan = CompleteLearningPlan(
            topic=topic,
            skill_level=skill_level,
            total_estimated_hours=total_hours,
            weeks=weekly_data,
            summary=getattr(result, "summary", ""),
            tips=tips
        )
        
        return plan
