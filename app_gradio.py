"""Web interface for the learning path generator."""

import os
import gradio as gr
from dotenv import load_dotenv
import dspy
from orchestrator import LearningPathOrchestrator

load_dotenv()


def setup_language_models():
    if os.getenv("FIREWORKS_API_KEY"):
        lm = dspy.LM(
            "fireworks_ai/accounts/fireworks/models/llama-v3p1-70b-instruct",
            api_key=os.getenv("FIREWORKS_API_KEY"),
            temperature=0.7,
            cache=True
        )
        return lm, lm, lm
    return None, None, None


def format_plan_as_markdown(plan):
    
    md = f"""# 📚 {plan.topic.upper()} Learning Plan
    
**Skill Level:** {plan.skill_level.capitalize()}  
**Total Duration:** 4 weeks ({plan.total_estimated_hours} hours)

---

## 📝 Overview

{plan.summary}

---

"""
    
    # Add each week
    for week in plan.weeks:
        md += f"""## Week {week['week_number']}: {week['title']}

**Description:** {week['description']}

### 🎯 Learning Objectives
"""
        for obj in week['learning_objectives']:
            md += f"- {obj}\n"
        
        md += f"\n### 📚 Resources\n\n"
        
        for i, resource in enumerate(week['resources'], 1):
            md += f"""**{i}. {resource['title']}** ({resource['type'].upper()})  
{resource['description']}  
"""
            if resource['url']:
                md += f"🔗 {resource['url']}\n"
            md += "\n"
        
        md += f"""### 💪 Practice Exercise

{week['practice_exercise']}

### 🏆 Milestone

{week['milestone']}

**⏱️ Estimated Time:** {week['estimated_hours']} hours

---

"""
    
    # Add tips
    md += "## ✨ Tips for Success\n\n"
    for tip in plan.tips:
        md += f"💡 {tip}\n\n"
    
    return md


def generate_learning_plan(topic, skill_level, progress=gr.Progress()):
    if not topic or not topic.strip():
        return "⚠️ Please enter a topic to learn!"
    
    planner_lm, executor_lm, aggregator_lm = setup_language_models()
    
    if not planner_lm:
        return """⚠️ **No API Key Found!**

Please set your Fireworks AI API key in your `.env` file:
```
FIREWORKS_API_KEY=your_key_here
```

Get your free key at: https://fireworks.ai/

Then restart the application.
"""
    
    try:
        import time
        orchestrator = LearningPathOrchestrator(
            planner_lm=planner_lm,
            executor_lm=executor_lm,
            aggregator_lm=aggregator_lm
        )
        
        progress(0, desc="🎯 Initializing ROMA agents...")
        time.sleep(0.4)
        
        progress(0.08, desc="🔧 Setting up Planner agent...")
        time.sleep(0.3)
        
        progress(0.15, desc="📋 Planner: Analyzing topic and skill level...")
        time.sleep(0.4)
        
        progress(0.22, desc="📋 Planner: Breaking down learning objectives...")
        time.sleep(0.3)
        
        progress(0.30, desc="📋 Planner: Creating 4-week curriculum structure...")
        time.sleep(0.3)
        
        progress(0.38, desc="🔍 Executor: Searching for Week 1 resources...")
        plan = orchestrator.generate_learning_plan(topic=topic, skill_level=skill_level.lower())
        
        progress(0.52, desc="🔍 Executor: Curating Week 2 materials...")
        time.sleep(0.25)
        progress(0.65, desc="🔍 Executor: Finding Week 3 learning paths...")
        time.sleep(0.25)
        progress(0.78, desc="🔍 Executor: Gathering Week 4 resources...")
        time.sleep(0.25)
        progress(0.88, desc="📝 Aggregator: Organizing learning materials...")
        time.sleep(0.3)
        progress(0.95, desc="📝 Aggregator: Finalizing your personalized plan...")
        time.sleep(0.3)
        progress(1.0, desc="✅ Complete! Your plan is ready!")
        
        return format_plan_as_markdown(plan)
        
    except Exception as e:
        return f"""❌ **Error Generating Plan**

{str(e)}

**Troubleshooting:**
- Check your API key is valid
- Ensure you have internet connection
- Verify your API credits/quota
- Try again in a few moments
"""


# Create Gradio interface with clean green theme
custom_theme = gr.themes.Soft(
    primary_hue="emerald",
    secondary_hue="green",
    neutral_hue="gray",
    font=gr.themes.GoogleFont("Inter"),
).set(
    button_primary_background_fill="#10b981",
    button_primary_background_fill_hover="#059669",
    button_primary_text_color="white",
    block_title_text_weight="600",
    block_label_text_weight="500",
    button_large_text_size="16px",
    radio_circle="",
)

with gr.Blocks(
    theme=custom_theme,
    title="Learning Path Generator | ROMA + Dobby",
    css="""
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');
        
        * {
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif !important;
        }
        
        .gradio-container {
            max-width: 1400px !important;
            background: #f8fafb !important;
        }
        
        .main {
            background: #f8fafb !important;
        }
        
        .input-section {
            background: white !important;
            border-radius: 16px !important;
            padding: 2rem !important;
            border: 1px solid #e5e7eb !important;
            box-shadow: 0 1px 3px rgba(0, 0, 0, 0.05) !important;
        }
        
        .output-section {
            background: white !important;
            border-radius: 16px !important;
            padding: 2rem !important;
            border: 1px solid #e5e7eb !important;
            min-height: 600px !important;
            box-shadow: 0 1px 3px rgba(0, 0, 0, 0.05) !important;
        }
        
        .generate-btn {
            background: #10b981 !important;
            border: none !important;
            border-radius: 10px !important;
            padding: 14px 28px !important;
            font-size: 16px !important;
            font-weight: 600 !important;
            color: white !important;
            cursor: pointer !important;
            transition: all 0.2s ease !important;
            box-shadow: 0 2px 8px rgba(16, 185, 129, 0.25) !important;
        }
        
        .generate-btn:hover {
            background: #059669 !important;
            transform: translateY(-1px) !important;
            box-shadow: 0 4px 12px rgba(16, 185, 129, 0.35) !important;
        }
        
        input, textarea {
            background: #ffffff !important;
            border: 1.5px solid #d1d5db !important;
            border-radius: 8px !important;
            color: #111827 !important;
            padding: 10px 14px !important;
            transition: all 0.2s !important;
            font-size: 14px !important;
        }
        
        input::placeholder, textarea::placeholder {
            color: #9ca3af !important;
        }
        
        input:focus, textarea:focus {
            border-color: #10b981 !important;
            box-shadow: 0 0 0 3px rgba(16, 185, 129, 0.1) !important;
            background: white !important;
        }
        
        label {
            color: #374151 !important;
            font-weight: 600 !important;
            font-size: 14px !important;
            margin-bottom: 6px !important;
        }
        
        .wrap.svelte-1116j96 {
            display: flex !important;
            gap: 0.5rem !important;
            background: transparent !important;
            border: none !important;
            padding: 0 !important;
        }
        
        .wrap.svelte-1116j96 input[type="radio"] {
            display: none !important;
        }
        
        .wrap.svelte-1116j96 label {
            flex: 1 !important;
            background: #f3f4f6 !important;
            color: #374151 !important;
            padding: 10px 20px !important;
            border-radius: 8px !important;
            border: 2px solid #e5e7eb !important;
            cursor: pointer !important;
            transition: all 0.2s ease !important;
            font-weight: 500 !important;
            text-align: center !important;
            font-size: 14px !important;
        }
        
        .wrap.svelte-1116j96 label:hover {
            background: #ecfdf5 !important;
            border-color: #10b981 !important;
            color: #059669 !important;
        }
        
        .wrap.svelte-1116j96 input[type="radio"]:checked + label {
            background: #10b981 !important;
            border-color: #10b981 !important;
            color: white !important;
            font-weight: 600 !important;
            box-shadow: 0 2px 8px rgba(16, 185, 129, 0.3) !important;
        }
        
        .example-btn {
            background: #ecfdf5 !important;
            border: 1.5px solid #10b981 !important;
            border-radius: 8px !important;
            color: #047857 !important;
            font-weight: 500 !important;
            transition: all 0.2s ease !important;
        }
        
        .example-btn:hover {
            background: #d1fae5 !important;
            border-color: #059669 !important;
            transform: translateY(-1px) !important;
        }
        
        .markdown, .markdown *, .prose, .prose * {
            color: #000000 !important;
        }
        
        .markdown h1, .prose h1 {
            color: #059669 !important;
            border-bottom: 2px solid #10b981 !important;
            padding-bottom: 0.5rem !important;
            font-weight: 700 !important;
        }
        
        .markdown h2, .prose h2 {
            color: #047857 !important;
            margin-top: 1.5rem !important;
            font-weight: 600 !important;
        }
        
        .markdown h3, .prose h3 {
            color: #065f46 !important;
            font-weight: 600 !important;
        }
        
        .markdown code, .prose code {
            background: #ecfdf5 !important;
            padding: 2px 6px !important;
            border-radius: 4px !important;
            color: #047857 !important;
            font-size: 0.9em !important;
        }
        
        .markdown strong, .prose strong {
            color: #059669 !important;
            font-weight: 700 !important;
        }
        
        .markdown li, .prose li {
            margin: 0.5rem 0 !important;
            color: #000000 !important;
        }
        
        .markdown p, .prose p {
            color: #000000 !important;
            margin: 0.75rem 0 !important;
        }
        
        .markdown a, .prose a {
            color: #10b981 !important;
            text-decoration: underline !important;
        }
        
        .markdown ul, .prose ul {
            color: #000000 !important;
        }
        
        .progress-text, .progress-level, .progress-level-inner, 
        .progress span, .progress div, .progress p {
            color: #000000 !important;
            font-weight: 700 !important;
            font-size: 15px !important;
            text-shadow: none !important;
        }
        
        .progress-bar, .progress, [role="progressbar"],
        .wrap.svelte-1cl284s, .progress-container {
            background: #e5e7eb !important;
            border-radius: 8px !important;
        }
        
        .progress-bar-fill, .progress-bar > div {
            background: #10b981 !important;
        }
        
        .progress-level {
            color: #000000 !important;
        }
        
        .progress-level-inner {
            color: #000000 !important;
        }
        
        footer, .footer, .svelte-1rjryqp {
            display: none !important;
        }
        
        .gradio-container .footer,
        .gradio-container footer,
        a[href*="gradio"],
        button[aria-label*="settings"],
        .share-button {
            display: none !important;
            visibility: hidden !important;
        }
    """
) as demo:
    
    # Header
    gr.HTML("""
    <div style="text-align: center; padding: 3rem 2rem; background: linear-gradient(135deg, #059669 0%, #10b981 100%); border-radius: 16px; margin-bottom: 2rem; box-shadow: 0 4px 20px rgba(16, 185, 129, 0.2);">
        <div style="font-size: 3.5rem; margin-bottom: 1rem;">🎓</div>
        <h1 style="color: #ffffff !important; font-size: 2.5rem; margin-bottom: 0.8rem; font-weight: 700;">
            Personalised Learning Path Generator
        </h1>
        <p style="color: #ffffff !important; font-size: 1.1rem; margin-bottom: 1rem; font-weight: 500;">
            AI-powered 4-week learning roadmaps using ROMA multi-agent architecture
        </p>
        <div style="display: inline-flex; gap: 0.8rem; margin-top: 0.5rem; flex-wrap: wrap; justify-content: center;">
            <span style="background: rgba(255,255,255,0.25); padding: 6px 14px; border-radius: 16px; color: #ffffff !important; font-size: 0.85rem; font-weight: 500;">
                🤖 ROMA Framework
            </span>
            <span style="background: rgba(255,255,255,0.25); padding: 6px 14px; border-radius: 16px; color: #ffffff !important; font-size: 0.85rem; font-weight: 500;">
                🔥 Llama 3.1 70B
            </span>
            <span style="background: rgba(255,255,255,0.25); padding: 6px 14px; border-radius: 16px; color: #ffffff !important; font-size: 0.85rem; font-weight: 500;">
                👨‍💻 Krishna
            </span>
        </div>
    </div>
    """)
    
    with gr.Row(equal_height=False):
        with gr.Column(scale=2, elem_classes="input-section"):
            gr.HTML("""
            <div style="margin-bottom: 1.5rem;">
                <h2 style="color: #000669; font-size: 1.6rem; font-weight: 700; margin-bottom: 0.5rem;">
                    📝 Configure Your Learning Plan
                </h2>
                <p style="color: #6b7280; font-size: 0.95rem;">
                    Tell us what you want to learn and we'll create a personalized roadmap
                </p>
            </div>
            """)
            
            topic_input = gr.Textbox(
                label="What would you like to learn?",
                placeholder="e.g., Machine Learning, Web Development, Python Programming",
                lines=2
            )
            
            skill_level = gr.Radio(
                label="Current Skill Level",
                choices=["Beginner", "Intermediate", "Advanced"],
                value="Beginner",
                info="Choose your current proficiency level"
            )
            
            generate_btn = gr.Button(
                "🚀 Generate Learning Plan",
                variant="primary",
                size="lg",
                elem_classes="generate-btn"
            )
            
            gr.HTML("""
            <div style="background: #ecfdf5; padding: 1.25rem; border-radius: 10px; border: 1.5px solid #10b981; margin-top: 1.5rem;">
                <h4 style="margin-top: 0; color: #047857; font-size: 1rem; font-weight: 700; margin-bottom: 0.75rem;">💡 Pro Tips</h4>
                <ul style="margin-bottom: 0; line-height: 1.8; color: #0f0f0f; font-size: 0.9rem; padding-left: 1.25rem;">
                    <li>Be specific with your topic for better results</li>
                    <li>Choose your honest skill level</li>
                    <li>Generation takes 30-60 seconds</li>
                    <li>Each plan includes 16 curated resources</li>
                </ul>
            </div>
            """)
            
            # Example buttons
            gr.HTML("""
            <div style="margin-top: 1.5rem;">
                <h4 style="color: #047857; font-size: 1rem; font-weight: 700; margin-bottom: 0.75rem;">🎯 Quick Examples</h4>
            </div>
            """)
            with gr.Row():
                example1 = gr.Button("🐍 Python Programming", size="sm", elem_classes="example-btn")
                example2 = gr.Button("🤖 Machine Learning", size="sm", elem_classes="example-btn")
                example3 = gr.Button("🌐 Web Development", size="sm", elem_classes="example-btn")
        
        with gr.Column(scale=3, elem_classes="output-section"):
            gr.HTML("""
            <div style="margin-bottom: 1.5rem;">
                <h2 style="color: #059669; font-size: 1.6rem; font-weight: 700; margin-bottom: 0.5rem;">
                    📚 Your Personalized Learning Plan
                </h2>
                <p style="color: #6b7280; font-size: 0.95rem;">
                    Your customized 4-week roadmap will appear here
                </p>
            </div>
            """)
            
            output = gr.Markdown(
                value="Your personalized learning plan will appear here...",
                show_label=False,
                elem_classes="markdown"
            )
    
    # Event handlers
    generate_btn.click(
        fn=generate_learning_plan,
        inputs=[topic_input, skill_level],
        outputs=output
    )
    
    # Example button handlers
    example1.click(
        lambda: ("Python Programming", "Beginner"),
        outputs=[topic_input, skill_level]
    )
    
    example2.click(
        lambda: ("Machine Learning", "Intermediate"),
        outputs=[topic_input, skill_level]
    )
    
    example3.click(
        lambda: ("Web Development", "Beginner"),
        outputs=[topic_input, skill_level]
    )
    
    # Footer
    gr.HTML("""
    <div style="margin-top: 2.5rem; padding: 2rem; background: white; border-radius: 16px; border: 1px solid #e5e7eb;">
        <h3 style="color: #059669; margin-top: 0; font-size: 1.5rem; font-weight: 700; text-align: center; margin-bottom: 1.5rem;">📖 About This Tool</h3>
        <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 1.5rem; margin-bottom: 1.5rem;">
            <div style="background: #f9fafb; padding: 1.25rem; border-radius: 10px; border: 1.5px solid #e5e7eb;">
                <h4 style="color: #047857; margin-bottom: 0.75rem; font-size: 1.05rem; font-weight: 700;">🤖 Multi-Agent System</h4>
                <p style="margin: 0; line-height: 1.7; color: #4b5563; font-size: 0.9rem;">
                    <strong style="color: #059669;">Planner:</strong> Breaks down topics<br>
                    <strong style="color: #059669;">Executor:</strong> Finds resources<br>
                    <strong style="color: #059669;">Aggregator:</strong> Creates plan
                </p>
            </div>
            <div style="background: #f9fafb; padding: 1.25rem; border-radius: 10px; border: 1.5px solid #e5e7eb;">
                <h4 style="color: #047857; margin-bottom: 0.75rem; font-size: 1.05rem; font-weight: 700;">📚 What You Get</h4>
                <p style="margin: 0; line-height: 1.7; color: #4b5563; font-size: 0.9rem;">
                    ✅ 4 weekly modules<br>
                    ✅ 16 curated resources<br>
                    ✅ Practice exercises<br>
                    ✅ Study tips & milestones
                </p>
            </div>
            <div style="background: #f9fafb; padding: 1.25rem; border-radius: 10px; border: 1.5px solid #e5e7eb;">
                <h4 style="color: #047857; margin-bottom: 0.75rem; font-size: 1.05rem; font-weight: 700;">⚡ Technology</h4>
                <p style="margin: 0; line-height: 1.7; color: #4b5563; font-size: 0.9rem;">
                    🤖 ROMA Framework<br>
                    🔥 Llama 3.1 70B<br>
                    🧠 DSPy coordination
                </p>
            </div>
        </div>
        <div style="text-align: center; padding-top: 1.5rem; border-top: 1.5px solid #e5e7eb;">
            <p style="margin: 0; color: #6b7280; font-size: 0.95rem;">
                <strong style="color: #059669;">Developed by Krishna</strong> | © 2025 | Built for Sentient Foundation
            </p>
        </div>
    </div>
    """)


if __name__ == "__main__":
    print("="*70)
    print("🎓 Learning Path Generator - ROMA + Dobby")
    print("="*70)
    print()
    
    # Check for API key
    if os.getenv("FIREWORKS_API_KEY"):
        print("✅ Using Llama 3.1 70B via Fireworks AI")
        print("🤖 ROMA Framework: Plan → Execute → Aggregate")
    else:
        print("⚠️  WARNING: No Fireworks API key found!")
        print()
        print("Please add to your .env file:")
        print("FIREWORKS_API_KEY=your_key_here")
        print()
        print("Get your free key at: https://fireworks.ai/")
        print()
    
    print("🌐 Opening interface at: http://127.0.0.1:7860")
    print("="*70)
    print()
    
    # Launch the interface
    demo.launch(
        server_name="127.0.0.1",
        server_port=7860,
        share=False,  # Set to True to create public link
        show_error=True,
        quiet=False
    )
