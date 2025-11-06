# Quick Start Guide

Get your Learning Path Generator running in 5 minutes!

## Prerequisites

- Python 3.12+ installed
- An API key from one of:
  - [OpenRouter](https://openrouter.ai/) (recommended - access to multiple models)
  - [OpenAI](https://platform.openai.com/)
  - [Anthropic](https://www.anthropic.com/)

## Installation

### Step 1: Install Dependencies

```bash
cd learning-path-generator
pip install -r requirements.txt
```

### Step 2: Configure API Keys

```bash
# Copy the example environment file
cp .env.example .env

# Edit .env and add your API key
# For OpenRouter (recommended):
OPENROUTER_API_KEY=your_key_here

# OR for OpenAI:
OPENAI_API_KEY=your_key_here
```

## Usage

### Interactive Mode (Easiest)

Just run the script without arguments:

```bash
python main.py
```

You'll be prompted for:
1. Topic to learn
2. Your current skill level

### Command Line Mode

```bash
# Generate a beginner plan
python main.py generate --topic "Python Programming" --level beginner

# Generate an intermediate plan
python main.py generate --topic "Machine Learning" --level intermediate

# Generate an advanced plan
python main.py generate --topic "Quantum Computing" --level advanced
```

### Short Syntax

```bash
python main.py generate -t "Web Development" -l beginner
```

## Example Output

```
🎯 Generating learning plan for: Machine Learning (beginner)

📋 Step 1/3: Planning curriculum...
   ✓ Created 4 weekly modules

⚙️  Step 2/3: Generating resources...
   → Week 1: Introduction to ML Fundamentals
   → Week 2: Supervised Learning Basics
   → Week 3: Model Evaluation and Optimization
   → Week 4: Real-World ML Projects
   ✓ Generated resources for all weeks

🔀 Step 3/3: Synthesizing final plan...
   ✓ Learning plan complete!

╭─────────────────────────────────────────────────╮
│ 📚 MACHINE LEARNING - BEGINNER LEVEL            │
│ Total Time: 40 hours over 4 weeks               │
╰─────────────────────────────────────────────────╯

[... detailed weekly breakdown ...]
```

## What You Get

Each learning plan includes:

- **4 Weekly Modules** with clear progression
- **Learning Objectives** for each week
- **Curated Resources** (articles, videos, tutorials, courses)
- **Practice Exercises** for hands-on learning
- **Milestones** to track your progress
- **Study Tips** for success
- **Time Estimates** for planning

## Customization

### Use Different Models

Edit `main.py` to change the models:

```python
planner_lm = dspy.LM(
    "openrouter/anthropic/claude-3-5-sonnet",  # More powerful model
    api_key=os.getenv("OPENROUTER_API_KEY"),
    temperature=0.7
)
```

### Adjust Temperature

Lower temperature (0.3-0.5) = More focused, deterministic
Higher temperature (0.7-0.9) = More creative, diverse

```python
planner_lm = dspy.LM(
    "openrouter/openai/gpt-4o-mini",
    temperature=0.3,  # More focused planning
    cache=True
)
```

## Troubleshooting

### "No API key found"

Make sure you:
1. Created `.env` file (copy from `.env.example`)
2. Added your API key to `.env`
3. Used the correct variable name (OPENROUTER_API_KEY, OPENAI_API_KEY, etc.)

### "Module not found"

Install dependencies:
```bash
pip install -r requirements.txt
```

### "Rate limit exceeded"

You've hit your API rate limit. Either:
- Wait a few minutes
- Upgrade your API plan
- Use a different provider

### Slow generation

This is normal! The system makes multiple LLM calls:
- 1 call for planning (4 weeks)
- 4 calls for resources (one per week)
- 1 call for aggregation

Total: ~6 API calls per learning plan

## Tips for Best Results

1. **Be Specific**: "Python for Data Science" > "Programming"
2. **Honest Skill Level**: Choose the level that matches your current knowledge
3. **Save Your Plan**: Copy the output to a file for reference
4. **Track Progress**: Check off completed resources and milestones
5. **Adjust as Needed**: Regenerate if you want different resources

## Next Steps

- Try different topics and skill levels
- Modify the agents in `agents/` to customize behavior
- Add web search integration for real resource URLs
- Build a web UI using Streamlit or Gradio
- Integrate with your existing Dobby projects (see MIGRATION.md)

## Need Help?

Check out:
- [README.md](README.md) - Full documentation
- [MIGRATION.md](MIGRATION.md) - Migrating from Dobby
- [ROMA GitHub](https://github.com/sentient-agi/ROMA) - Framework docs
