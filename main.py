"""
Main CLI Application for Learning Path Generator
"""

import os
import sys
from dotenv import load_dotenv
import dspy
import typer
from rich.console import Console
from rich.panel import Panel
from rich.markdown import Markdown
from rich.table import Table
from orchestrator import LearningPathOrchestrator

# Load environment variables
load_dotenv()

app = typer.Typer()
console = Console()


def setup_language_models():
    """
    Configure language models for the agents.
    Uses OpenRouter by default, falls back to other providers.
    """
    # Try OpenRouter first (recommended - single key for all models)
    if os.getenv("OPENROUTER_API_KEY"):
        planner_lm = dspy.LM(
            "openrouter/openai/gpt-4o-mini",
            api_key=os.getenv("OPENROUTER_API_KEY"),
            temperature=0.7,
            cache=True
        )
        executor_lm = dspy.LM(
            "openrouter/openai/gpt-4o-mini",
            api_key=os.getenv("OPENROUTER_API_KEY"),
            temperature=0.6,
            cache=True
        )
        aggregator_lm = dspy.LM(
            "openrouter/openai/gpt-4o-mini",
            api_key=os.getenv("OPENROUTER_API_KEY"),
            temperature=0.5,
            cache=True
        )
        return planner_lm, executor_lm, aggregator_lm
    
    # Fallback to OpenAI
    elif os.getenv("OPENAI_API_KEY"):
        planner_lm = dspy.LM(
            "openai/gpt-4o-mini",
            api_key=os.getenv("OPENAI_API_KEY"),
            temperature=0.7
        )
        executor_lm = dspy.LM(
            "openai/gpt-4o-mini",
            api_key=os.getenv("OPENAI_API_KEY"),
            temperature=0.6
        )
        aggregator_lm = dspy.LM(
            "openai/gpt-4o-mini",
            api_key=os.getenv("OPENAI_API_KEY"),
            temperature=0.5
        )
        return planner_lm, executor_lm, aggregator_lm
    
    # Fallback to Anthropic
    elif os.getenv("ANTHROPIC_API_KEY"):
        planner_lm = dspy.LM(
            "anthropic/claude-3-haiku-20240307",
            api_key=os.getenv("ANTHROPIC_API_KEY"),
            temperature=0.7
        )
        executor_lm = dspy.LM(
            "anthropic/claude-3-haiku-20240307",
            api_key=os.getenv("ANTHROPIC_API_KEY"),
            temperature=0.6
        )
        aggregator_lm = dspy.LM(
            "anthropic/claude-3-haiku-20240307",
            api_key=os.getenv("ANTHROPIC_API_KEY"),
            temperature=0.5
        )
        return planner_lm, executor_lm, aggregator_lm
    
    else:
        console.print("[red]❌ Error: No API key found![/red]")
        console.print("\nPlease set one of the following in your .env file:")
        console.print("  - OPENROUTER_API_KEY (recommended)")
        console.print("  - OPENAI_API_KEY")
        console.print("  - ANTHROPIC_API_KEY")
        sys.exit(1)


def display_learning_plan(plan):
    """Display the learning plan in a beautiful format."""
    
    # Header
    console.print()
    console.print(Panel.fit(
        f"[bold cyan]📚 {plan.topic.upper()} - {plan.skill_level.upper()} LEVEL[/bold cyan]\n"
        f"[dim]Total Time: {plan.total_estimated_hours} hours over 4 weeks[/dim]",
        border_style="cyan"
    ))
    console.print()
    
    # Summary
    console.print(Panel(
        plan.summary,
        title="[bold]📝 Overview[/bold]",
        border_style="green"
    ))
    console.print()
    
    # Weekly breakdown
    for week in plan.weeks:
        # Week header
        console.print(f"[bold blue]━━━ Week {week['week_number']}: {week['title']} ━━━[/bold blue]")
        console.print(f"[dim]{week['description']}[/dim]")
        console.print()
        
        # Learning objectives
        console.print("[yellow]🎯 Learning Objectives:[/yellow]")
        for obj in week['learning_objectives']:
            console.print(f"  • {obj}")
        console.print()
        
        # Resources table
        table = Table(title="📚 Resources", show_header=True, header_style="bold magenta")
        table.add_column("Type", style="cyan", width=12)
        table.add_column("Title", style="white")
        table.add_column("Description", style="dim")
        
        for resource in week['resources']:
            table.add_row(
                resource['type'].upper(),
                resource['title'],
                resource['description'][:60] + "..." if len(resource['description']) > 60 else resource['description']
            )
        
        console.print(table)
        console.print()
        
        # Practice exercise
        console.print(f"[green]💪 Practice Exercise:[/green]")
        console.print(f"  {week['practice_exercise']}")
        console.print()
        
        # Milestone
        console.print(f"[bold]🏆 Milestone:[/bold] {week['milestone']}")
        console.print(f"[dim]⏱️  Estimated time: {week['estimated_hours']} hours[/dim]")
        console.print()
    
    # Tips
    console.print(Panel(
        "\n".join([f"💡 {tip}" for tip in plan.tips]),
        title="[bold]✨ Tips for Success[/bold]",
        border_style="yellow"
    ))
    console.print()


@app.command()
def generate(
    topic: str = typer.Option(..., "--topic", "-t", help="Learning topic (e.g., 'Machine Learning')"),
    level: str = typer.Option("beginner", "--level", "-l", help="Skill level: beginner, intermediate, advanced")
):
    """
    Generate a personalized 4-week learning plan.
    """
    # Validate skill level
    valid_levels = ["beginner", "intermediate", "advanced"]
    if level.lower() not in valid_levels:
        console.print(f"[red]❌ Invalid skill level. Choose from: {', '.join(valid_levels)}[/red]")
        sys.exit(1)
    
    # Setup language models
    console.print("[cyan]🔧 Setting up AI agents...[/cyan]")
    planner_lm, executor_lm, aggregator_lm = setup_language_models()
    
    # Create orchestrator
    orchestrator = LearningPathOrchestrator(
        planner_lm=planner_lm,
        executor_lm=executor_lm,
        aggregator_lm=aggregator_lm
    )
    
    # Generate plan
    try:
        plan = orchestrator.generate_learning_plan(topic=topic, skill_level=level.lower())
        display_learning_plan(plan)
        
        console.print("[bold green]✅ Learning plan generated successfully![/bold green]")
        console.print("\n[dim]Tip: Save this plan and track your progress weekly![/dim]")
        
    except Exception as e:
        console.print(f"[red]❌ Error generating plan: {str(e)}[/red]")
        console.print("\n[dim]Check your API keys and internet connection.[/dim]")
        sys.exit(1)


@app.command()
def interactive():
    """
    Interactive mode - prompts for topic and skill level.
    """
    console.print(Panel.fit(
        "[bold cyan]🎓 Personalised Learning Path Generator[/bold cyan]\n"
        "[dim]Powered by ROMA Multi-Agent Framework[/dim]",
        border_style="cyan"
    ))
    console.print()
    
    # Get topic
    topic = typer.prompt("📚 What would you like to learn?")
    
    # Get skill level
    console.print("\n[cyan]Current skill level:[/cyan]")
    console.print("  1. Beginner (new to this topic)")
    console.print("  2. Intermediate (some experience)")
    console.print("  3. Advanced (looking to deepen expertise)")
    
    level_choice = typer.prompt("\nChoose (1-3)", type=int, default=1)
    level_map = {1: "beginner", 2: "intermediate", 3: "advanced"}
    level = level_map.get(level_choice, "beginner")
    
    console.print()
    
    # Setup and generate
    console.print("[cyan]🔧 Setting up AI agents...[/cyan]")
    planner_lm, executor_lm, aggregator_lm = setup_language_models()
    
    orchestrator = LearningPathOrchestrator(
        planner_lm=planner_lm,
        executor_lm=executor_lm,
        aggregator_lm=aggregator_lm
    )
    
    try:
        plan = orchestrator.generate_learning_plan(topic=topic, skill_level=level)
        display_learning_plan(plan)
        
        console.print("[bold green]✅ Learning plan generated successfully![/bold green]")
        console.print("\n[dim]Tip: Save this plan and track your progress weekly![/dim]")
        
    except Exception as e:
        console.print(f"[red]❌ Error generating plan: {str(e)}[/red]")
        console.print("\n[dim]Check your API keys and internet connection.[/dim]")
        sys.exit(1)


if __name__ == "__main__":
    # If no arguments provided, run interactive mode
    if len(sys.argv) == 1:
        interactive()
    else:
        app()
