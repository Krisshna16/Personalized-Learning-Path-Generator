# Architecture Overview

## System Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                         USER INPUT                          │
│                  (Topic + Skill Level)                      │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                    ORCHESTRATOR                             │
│            (LearningPathOrchestrator)                       │
│                                                             │
│  Coordinates the 3-agent workflow:                          │
│  Plan → Execute → Aggregate                                 │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
        ┌─────────────────────────────────────┐
        │     STEP 1: PLANNING PHASE          │
        └─────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                    PLANNER AGENT                            │
│                  (LearningPlanner)                          │
│                                                             │
│  Input:  Topic, Skill Level                                 │
│  Model:  GPT-4o-mini (temp: 0.7)                           │
│  Output: 4 WeeklyModule objects                             │
│                                                             │
│  Each module contains:                                      │
│  - Week number                                              │
│  - Title                                                    │
│  - Description                                              │
│  - Learning objectives                                      │
│  - Estimated hours                                          │
│  - Milestone                                                │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
        ┌─────────────────────────────────────┐
        │    STEP 2: EXECUTION PHASE          │
        │    (Runs 4 times, once per week)    │
        └─────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                   EXECUTOR AGENT                            │
│                 (ResourceExecutor)                          │
│                                                             │
│  Input:  Weekly module details                             │
│  Model:  GPT-4o-mini (temp: 0.6)                           │
│  Output: Resources + Practice exercise                      │
│                                                             │
│  Generates 4 resources per week:                            │
│  - Type (article/video/tutorial/quiz)                       │
│  - Title                                                    │
│  - Description                                              │
│  - URL/search query                                         │
│  - Difficulty level                                         │
│                                                             │
│  Plus: 1 hands-on practice exercise                         │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
        ┌─────────────────────────────────────┐
        │   STEP 3: AGGREGATION PHASE         │
        └─────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                  AGGREGATOR AGENT                           │
│                 (PlanAggregator)                            │
│                                                             │
│  Input:  All weekly data                                    │
│  Model:  GPT-4o-mini (temp: 0.5)                           │
│  Output: Complete learning plan                             │
│                                                             │
│  Synthesizes:                                               │
│  - Executive summary                                        │
│  - Study tips (3-4 tips)                                    │
│  - Final motivational advice                                │
│  - Total time estimate                                      │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                    FINAL OUTPUT                             │
│              (CompleteLearningPlan)                         │
│                                                             │
│  Complete 4-week learning plan with:                        │
│  - Topic & skill level                                      │
│  - Total hours                                              │
│  - 4 weekly modules                                         │
│  - 16 total resources (4 per week)                          │
│  - 4 practice exercises                                     │
│  - Summary & tips                                           │
└─────────────────────────────────────────────────────────────┘
```

## Data Flow Diagram

```
User Input
    │
    ├─ topic: "Machine Learning"
    └─ skill_level: "beginner"
    │
    ▼
Planner Agent
    │
    ├─ Week 1: ML Fundamentals
    ├─ Week 2: Supervised Learning
    ├─ Week 3: Model Evaluation
    └─ Week 4: Real Projects
    │
    ▼
Executor Agent (Week 1)
    │
    ├─ Resource 1: Video - "ML Crash Course"
    ├─ Resource 2: Article - "Introduction to ML"
    ├─ Resource 3: Tutorial - "Python for ML"
    ├─ Resource 4: Quiz - "ML Fundamentals Test"
    └─ Exercise: "Build linear regression"
    │
    ▼
Executor Agent (Week 2)
    │
    ├─ Resource 1: Course - "Supervised Learning"
    ├─ Resource 2: Video - "Classification 101"
    ├─ Resource 3: Article - "Regression vs Classification"
    ├─ Resource 4: Tutorial - "Scikit-learn Basics"
    └─ Exercise: "Implement decision tree"
    │
    ▼
[Weeks 3 & 4 similar...]
    │
    ▼
Aggregator Agent
    │
    ├─ Summary: "Comprehensive 4-week ML journey..."
    ├─ Tip 1: "Practice coding daily"
    ├─ Tip 2: "Join ML communities"
    ├─ Tip 3: "Build projects alongside theory"
    └─ Total: 40 hours
    │
    ▼
Complete Learning Plan
```

## Component Interaction

### 1. Orchestrator (`orchestrator.py`)

**Responsibility**: Coordinates the entire workflow

```python
class LearningPathOrchestrator:
    def __init__(self, planner_lm, executor_lm, aggregator_lm):
        self.planner = LearningPlanner(lm=planner_lm)
        self.executor = ResourceExecutor(lm=executor_lm)
        self.aggregator = PlanAggregator(lm=aggregator_lm)
    
    def generate_learning_plan(self, topic, skill_level):
        # Step 1: Plan
        modules = self.planner.forward(topic, skill_level)
        
        # Step 2: Execute (for each week)
        weekly_data = []
        for module in modules:
            resources = self.executor.forward(module)
            weekly_data.append({...})
        
        # Step 3: Aggregate
        plan = self.aggregator.forward(topic, skill_level, weekly_data)
        return plan
```

### 2. Planner Agent (`agents/planner.py`)

**Responsibility**: Break down topic into curriculum

```python
class LearningPlanner(dspy.Module):
    def forward(self, topic, skill_level):
        # Uses Chain-of-Thought to reason about:
        # - Topic complexity
        # - Skill level requirements
        # - Progressive learning path
        # - Appropriate pacing
        
        # Returns: List[WeeklyModule]
```

**DSPy Signature**: `LearningPlanSignature`
- Inputs: topic, skill_level
- Outputs: 4 weeks × (title, description, objectives, hours, milestone)

### 3. Executor Agent (`agents/executor.py`)

**Responsibility**: Generate learning resources

```python
class ResourceExecutor(dspy.Module):
    def forward(self, week_title, week_description, objectives, skill_level):
        # Uses Chain-of-Thought to:
        # - Match resources to objectives
        # - Diversify resource types
        # - Suggest appropriate URLs
        # - Create practice exercises
        
        # Returns: Dict with resources and exercise
```

**DSPy Signature**: `ResourceGenerationSignature`
- Inputs: week details, objectives, skill_level
- Outputs: 4 resources + practice exercise

### 4. Aggregator Agent (`agents/aggregator.py`)

**Responsibility**: Synthesize complete plan

```python
class PlanAggregator(dspy.Module):
    def forward(self, topic, skill_level, weekly_data):
        # Uses Chain-of-Thought to:
        # - Create cohesive summary
        # - Generate study tips
        # - Add motivational content
        # - Calculate totals
        
        # Returns: CompleteLearningPlan
```

**DSPy Signature**: `PlanSynthesisSignature`
- Inputs: topic, skill_level, plan_overview
- Outputs: summary, tips, final_advice

## Technology Stack

### Core Framework
- **ROMA**: Meta-agent framework (concept)
- **DSPy**: LLM programming framework (implementation)

### LLM Providers
- **OpenRouter**: Multi-model access (recommended)
- **OpenAI**: GPT models
- **Anthropic**: Claude models
- **Google**: Gemini models

### Python Libraries
- **dspy-ai**: Agent framework
- **pydantic**: Data validation
- **typer**: CLI interface
- **rich**: Terminal UI
- **python-dotenv**: Environment management

## Design Patterns

### 1. Strategy Pattern
Different LLMs can be swapped per agent:
```python
planner_lm = dspy.LM("openai/gpt-4o-mini")
executor_lm = dspy.LM("anthropic/claude-3-haiku")
aggregator_lm = dspy.LM("google/gemini-flash")
```

### 2. Chain of Responsibility
Each agent processes and passes data to the next:
```
Planner → Executor → Aggregator
```

### 3. Template Method
All agents follow the same pattern:
```python
class Agent(dspy.Module):
    def __init__(self, lm):
        self.lm = lm
        self.predictor = dspy.ChainOfThought(Signature)
    
    def forward(self, inputs):
        with dspy.context(lm=self.lm):
            return self.predictor(**inputs)
```

### 4. Builder Pattern
Orchestrator builds the complete plan step by step:
```python
plan = (orchestrator
    .plan(topic, level)
    .execute_for_each_week()
    .aggregate()
    .build())
```

## Scalability Considerations

### Current Limitations
- Sequential execution (one week at a time)
- No caching between runs
- Single user, no concurrency

### Future Improvements
- **Parallel Execution**: Process all 4 weeks simultaneously
- **Caching**: Store common curriculum patterns
- **Batch Processing**: Generate multiple plans efficiently
- **Async/Await**: Non-blocking API calls
- **Database**: Persist plans and track progress

## Security & Privacy

### API Keys
- Stored in `.env` file (not committed)
- Loaded via `python-dotenv`
- Never hardcoded

### User Data
- No data collection
- No external storage
- Plans generated on-demand
- No tracking or analytics

## Performance Metrics

### API Calls
- Planner: 1 call
- Executor: 4 calls (one per week)
- Aggregator: 1 call
- **Total: 6 calls per plan**

### Latency
- Planner: ~5-10s
- Executor (per week): ~3-5s
- Aggregator: ~3-5s
- **Total: ~25-40s**

### Cost (GPT-4o-mini via OpenRouter)
- Input tokens: ~2,000
- Output tokens: ~3,000
- **Cost: ~$0.01-0.03 per plan**

## Error Handling

### API Errors
- Retry logic (built into DSPy)
- Fallback models
- User-friendly error messages

### Validation
- Pydantic models validate all data
- Type checking at runtime
- Graceful degradation

## Testing Strategy

### Unit Tests
- Test each agent independently
- Mock LLM responses
- Validate data structures

### Integration Tests
- Test full workflow
- Real API calls (with test key)
- Verify output format

### Manual Testing
- Try various topics
- Test all skill levels
- Check edge cases
