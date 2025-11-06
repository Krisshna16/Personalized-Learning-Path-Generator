# Migration Guide: Dobby to ROMA

This guide helps you migrate existing Dobby-based projects to ROMA.

## Key Differences

### Architecture

**Dobby:**
- Single-agent or simple multi-agent setup
- Linear task execution
- Limited hierarchical decomposition

**ROMA:**
- Recursive multi-agent framework
- Hierarchical task decomposition
- Plan-Execute-Aggregate pattern
- Parallel execution support

### Core Components Mapping

| Dobby Concept | ROMA Equivalent | Notes |
|---------------|-----------------|-------|
| `Agent` | `dspy.Module` | Base class for agents |
| `Task` | `Signature` | Task definition with inputs/outputs |
| `Chain` | `ChainOfThought` | Reasoning strategy |
| `Tool` | `tools` parameter | Function calling |
| `Memory` | Context/Storage | Execution-scoped storage |

## Migration Steps

### 1. Update Dependencies

**Old (Dobby):**
```python
# requirements.txt
dobby-ai>=1.0.0
```

**New (ROMA):**
```python
# requirements.txt
dspy-ai>=2.4.0
```

### 2. Refactor Agent Structure

**Old (Dobby):**
```python
from dobby import Agent, Task

class MyAgent(Agent):
    def run(self, input_data):
        # Process input
        return output
```

**New (ROMA):**
```python
import dspy

class MySignature(dspy.Signature):
    """Task description"""
    input_field: str = dspy.InputField(desc="Input description")
    output_field: str = dspy.OutputField(desc="Output description")

class MyAgent(dspy.Module):
    def __init__(self, lm=None):
        super().__init__()
        self.lm = lm
        self.predictor = dspy.ChainOfThought(MySignature)
    
    def forward(self, input_data):
        if self.lm:
            with dspy.context(lm=self.lm):
                result = self.predictor(input_field=input_data)
        else:
            result = self.predictor(input_field=input_data)
        return result.output_field
```

### 3. Update Multi-Agent Orchestration

**Old (Dobby):**
```python
agent1 = Agent1()
agent2 = Agent2()

result1 = agent1.run(input)
result2 = agent2.run(result1)
```

**New (ROMA):**
```python
# Use Atomizer, Planner, Executor, Aggregator pattern
from roma_dspy import Atomizer, Planner, Executor, Aggregator

atomizer = Atomizer(lm=lm)
planner = Planner(lm=lm)
executor = Executor(lm=lm)
aggregator = Aggregator(lm=lm)

# Recursive decomposition
atomized = atomizer.forward(task)
if atomized.is_atomic:
    result = executor.forward(task)
else:
    plan = planner.forward(task)
    # Process subtasks...
    result = aggregator.forward(task, subtask_results)
```

### 4. Update LLM Configuration

**Old (Dobby):**
```python
agent = Agent(model="gpt-4", api_key="...")
```

**New (ROMA):**
```python
import dspy

lm = dspy.LM(
    "openrouter/openai/gpt-4o-mini",
    api_key=os.getenv("OPENROUTER_API_KEY"),
    temperature=0.7,
    cache=True
)

agent = MyAgent(lm=lm)
```

### 5. Tool/Function Calling

**Old (Dobby):**
```python
@agent.tool
def my_tool(param):
    return result

agent.register_tool(my_tool)
```

**New (ROMA):**
```python
def my_tool(param: str) -> str:
    """Tool description"""
    return result

executor = Executor(
    lm=lm,
    tools=[my_tool],
    prediction_strategy="react"
)
```

## Example: Complete Migration

### Before (Dobby)

```python
from dobby import Agent, Chain

class ResearchAgent(Agent):
    def run(self, topic):
        # Research logic
        return research_results

class WriterAgent(Agent):
    def run(self, research):
        # Writing logic
        return article

# Usage
researcher = ResearchAgent(model="gpt-4")
writer = WriterAgent(model="gpt-4")

research = researcher.run("AI Safety")
article = writer.run(research)
```

### After (ROMA)

```python
import dspy
from orchestrator import LearningPathOrchestrator

# Define signatures
class ResearchSignature(dspy.Signature):
    """Research a topic"""
    topic: str = dspy.InputField()
    research_results: str = dspy.OutputField()

class WritingSignature(dspy.Signature):
    """Write article from research"""
    research: str = dspy.InputField()
    article: str = dspy.OutputField()

# Create agents
class ResearchAgent(dspy.Module):
    def __init__(self, lm):
        super().__init__()
        self.lm = lm
        self.researcher = dspy.ChainOfThought(ResearchSignature)
    
    def forward(self, topic):
        with dspy.context(lm=self.lm):
            return self.researcher(topic=topic).research_results

class WriterAgent(dspy.Module):
    def __init__(self, lm):
        super().__init__()
        self.lm = lm
        self.writer = dspy.ChainOfThought(WritingSignature)
    
    def forward(self, research):
        with dspy.context(lm=self.lm):
            return self.writer(research=research).article

# Usage
lm = dspy.LM("openrouter/openai/gpt-4o-mini")
researcher = ResearchAgent(lm=lm)
writer = WriterAgent(lm=lm)

research = researcher.forward("AI Safety")
article = writer.forward(research)
```

## Benefits of Migration

1. **Better Structure**: ROMA's recursive architecture handles complex tasks better
2. **Transparency**: Clear separation of planning, execution, and aggregation
3. **Parallelization**: Built-in support for parallel task execution
4. **Flexibility**: Easy to swap models and strategies per agent
5. **Community**: Active open-source development and support

## Common Issues

### Issue: "Module has no attribute 'run'"
**Solution**: Replace `.run()` with `.forward()` in ROMA

### Issue: "API key not found"
**Solution**: Use environment variables and `python-dotenv`:
```python
from dotenv import load_dotenv
load_dotenv()
```

### Issue: "Signature validation error"
**Solution**: Ensure all InputField and OutputField are properly typed

## Need Help?

- [ROMA GitHub](https://github.com/sentient-agi/ROMA)
- [ROMA Documentation](https://github.com/sentient-agi/ROMA/blob/main/README.md)
- [DSPy Documentation](https://dspy-docs.vercel.app/)
