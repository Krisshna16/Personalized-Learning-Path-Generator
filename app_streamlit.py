"""
Streamlit Web Interface for Learning Path Generator
Feature-rich GUI with export options and progress tracking
"""

import os
import streamlit as st
from dotenv import load_dotenv
import dspy
from orchestrator import LearningPathOrchestrator
import json

# Load environment variables
load_dotenv()

# Page config
st.set_page_config(
    page_title="Learning Path Generator",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        text-align: center;
        color: #1f77b4;
        margin-bottom: 1rem;
    }
    .sub-header {
        text-align: center;
        color: #666;
        margin-bottom: 2rem;
    }
    .week-card {
        background-color: #f0f2f6;
        padding: 1.5rem;
        border-radius: 10px;
        margin-bottom: 1.5rem;
        border-left: 5px solid #1f77b4;
    }
    .resource-item {
        background-color: white;
        padding: 1rem;
        border-radius: 5px;
        margin-bottom: 0.5rem;
        border-left: 3px solid #ff7f0e;
    }
    .tip-box {
        background-color: #fff3cd;
        padding: 1rem;
        border-radius: 5px;
        border-left: 4px solid #ffc107;
        margin-bottom: 0.5rem;
    }
</style>
""", unsafe_allow_html=True)


@st.cache_resource
def setup_language_models():
    """Configure language models for the agents."""
    # Try OpenRouter first
    if os.getenv("OPENROUTER_API_KEY"):
        lm = dspy.LM(
            "openrouter/openai/gpt-4o-mini",
            api_key=os.getenv("OPENROUTER_API_KEY"),
            temperature=0.7,
            cache=True
        )
        return lm, lm, lm, "OpenRouter"
    
    # Fallback to OpenAI
    elif os.getenv("OPENAI_API_KEY"):
        lm = dspy.LM(
            "openai/gpt-4o-mini",
            api_key=os.getenv("OPENAI_API_KEY"),
            temperature=0.7
        )
        return lm, lm, lm, "OpenAI"
    
    # Fallback to Anthropic
    elif os.getenv("ANTHROPIC_API_KEY"):
        lm = dspy.LM(
            "anthropic/claude-3-haiku-20240307",
            api_key=os.getenv("ANTHROPIC_API_KEY"),
            temperature=0.7
        )
        return lm, lm, lm, "Anthropic"
    
    else:
        return None, None, None, None


def display_learning_plan(plan):
    """Display the learning plan in a beautiful format."""
    
    # Header
    st.markdown(f'<div class="main-header">📚 {plan.topic.upper()}</div>', unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Skill Level", plan.skill_level.capitalize())
    with col2:
        st.metric("Duration", "4 weeks")
    with col3:
        st.metric("Total Hours", plan.total_estimated_hours)
    
    st.markdown("---")
    
    # Summary
    st.subheader("📝 Overview")
    st.info(plan.summary)
    
    st.markdown("---")
    
    # Weekly breakdown
    for week in plan.weeks:
        with st.container():
            st.markdown(f"""
            <div class="week-card">
                <h2>Week {week['week_number']}: {week['title']}</h2>
                <p><strong>Description:</strong> {week['description']}</p>
            </div>
            """, unsafe_allow_html=True)
            
            # Learning objectives
            st.markdown("**🎯 Learning Objectives:**")
            for obj in week['learning_objectives']:
                st.markdown(f"- {obj}")
            
            # Resources
            st.markdown("**📚 Resources:**")
            for i, resource in enumerate(week['resources'], 1):
                with st.expander(f"{i}. {resource['title']} ({resource['type'].upper()})"):
                    st.write(resource['description'])
                    if resource['url']:
                        st.markdown(f"🔗 [{resource['url']}]({resource['url']})")
            
            # Practice exercise
            st.markdown("**💪 Practice Exercise:**")
            st.success(week['practice_exercise'])
            
            # Milestone
            col1, col2 = st.columns([3, 1])
            with col1:
                st.markdown(f"**🏆 Milestone:** {week['milestone']}")
            with col2:
                st.markdown(f"**⏱️ Time:** {week['estimated_hours']}h")
            
            st.markdown("---")
    
    # Tips
    st.subheader("✨ Tips for Success")
    for tip in plan.tips:
        st.markdown(f'<div class="tip-box">💡 {tip}</div>', unsafe_allow_html=True)


def main():
    # Sidebar
    with st.sidebar:
        st.image("https://img.icons8.com/fluency/96/000000/graduation-cap.png", width=80)
        st.title("🎓 Learning Path Generator")
        st.caption("Developed by Krishna")
        st.markdown("---")
        
        # Check API key
        planner_lm, executor_lm, aggregator_lm, provider = setup_language_models()
        
        if provider:
            st.success(f"✅ Connected: {provider}")
        else:
            st.error("❌ No API Key Found!")
            st.warning("""
            Please set one of these in `.env`:
            - OPENROUTER_API_KEY
            - OPENAI_API_KEY
            - ANTHROPIC_API_KEY
            """)
            st.stop()
        
        st.markdown("---")
        
        # Input form
        st.subheader("📝 Create Your Plan")
        
        topic = st.text_input(
            "What would you like to learn?",
            placeholder="e.g., Machine Learning",
            help="Be specific for better results"
        )
        
        skill_level = st.selectbox(
            "Current Skill Level",
            ["Beginner", "Intermediate", "Advanced"],
            help="Choose your current proficiency"
        )
        
        generate_btn = st.button("🚀 Generate Plan", type="primary", use_container_width=True)
        
        st.markdown("---")
        
        # Quick examples
        st.subheader("🎯 Quick Examples")
        if st.button("Python (Beginner)", use_container_width=True):
            st.session_state.example_topic = "Python Programming"
            st.session_state.example_level = "Beginner"
            st.rerun()
        
        if st.button("Machine Learning (Intermediate)", use_container_width=True):
            st.session_state.example_topic = "Machine Learning"
            st.session_state.example_level = "Intermediate"
            st.rerun()
        
        if st.button("Web Development (Beginner)", use_container_width=True):
            st.session_state.example_topic = "Web Development"
            st.session_state.example_level = "Beginner"
            st.rerun()
        
        st.markdown("---")
        
        # About
        with st.expander("ℹ️ About"):
            st.markdown("""
            **Multi-Agent System**
            - Planner: Curriculum design
            - Executor: Resource generation
            - Aggregator: Plan synthesis
            
            **Powered by:**
            - ROMA Framework
            - DSPy
            - Streamlit
            """)
    
    # Main content
    # Handle examples
    if 'example_topic' in st.session_state:
        topic = st.session_state.example_topic
        skill_level = st.session_state.example_level
        generate_btn = True
        del st.session_state.example_topic
        del st.session_state.example_level
    
    # Header
    if 'plan' not in st.session_state:
        st.markdown('<div class="main-header">🎓 Personalised Learning Path Generator</div>', unsafe_allow_html=True)
        st.markdown('<div class="sub-header">Generate a customized 4-week learning plan for any topic</div>', unsafe_allow_html=True)
        
        # Features
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.info("📋 **4-Week Plans**\nStructured curriculum")
        with col2:
            st.info("📚 **Curated Resources**\nArticles, videos, tutorials")
        with col3:
            st.info("💪 **Practice Exercises**\nHands-on learning")
        with col4:
            st.info("🏆 **Milestones**\nTrack your progress")
        
        st.markdown("---")
        
        # Instructions
        st.markdown("""
        ### 🚀 How to Use
        
        1. Enter a topic you want to learn in the sidebar
        2. Select your current skill level
        3. Click "Generate Plan" and wait 30-60 seconds
        4. Review your personalized learning plan
        5. Export or save for future reference
        
        **Tips for best results:**
        - Be specific with your topic (e.g., "Python for Data Science" vs "Programming")
        - Choose honest skill level for appropriate content
        - Each plan takes about 40 hours over 4 weeks
        """)
    
    # Generate plan
    if generate_btn and topic:
        with st.spinner("🎯 Generating your personalized learning plan..."):
            try:
                # Create orchestrator
                orchestrator = LearningPathOrchestrator(
                    planner_lm=planner_lm,
                    executor_lm=executor_lm,
                    aggregator_lm=aggregator_lm
                )
                
                # Progress indicators
                progress_bar = st.progress(0)
                status_text = st.empty()
                
                status_text.text("📋 Planning curriculum...")
                progress_bar.progress(25)
                
                # Generate plan
                plan = orchestrator.generate_learning_plan(
                    topic=topic,
                    skill_level=skill_level.lower()
                )
                
                progress_bar.progress(100)
                status_text.text("✅ Complete!")
                
                # Store in session state
                st.session_state.plan = plan
                
                # Clear progress indicators
                progress_bar.empty()
                status_text.empty()
                
                st.success("✅ Learning plan generated successfully!")
                st.rerun()
                
            except Exception as e:
                st.error(f"❌ Error: {str(e)}")
                st.info("""
                **Troubleshooting:**
                - Check your API key is valid
                - Ensure internet connection
                - Verify API credits/quota
                - Try again in a few moments
                """)
    
    # Display plan if exists
    if 'plan' in st.session_state:
        plan = st.session_state.plan
        
        # Export options
        col1, col2, col3 = st.columns([1, 1, 3])
        with col1:
            # Export as JSON
            json_data = json.dumps(plan.dict(), indent=2)
            st.download_button(
                "📥 Download JSON",
                json_data,
                file_name=f"{plan.topic.replace(' ', '_')}_plan.json",
                mime="application/json"
            )
        
        with col2:
            # Export as Markdown
            md_content = f"# {plan.topic} Learning Plan\n\n"
            md_content += f"**Level:** {plan.skill_level}\n\n"
            md_content += f"## Summary\n{plan.summary}\n\n"
            for week in plan.weeks:
                md_content += f"## Week {week['week_number']}: {week['title']}\n"
                md_content += f"{week['description']}\n\n"
            
            st.download_button(
                "📥 Download Markdown",
                md_content,
                file_name=f"{plan.topic.replace(' ', '_')}_plan.md",
                mime="text/markdown"
            )
        
        with col3:
            if st.button("🔄 Generate New Plan"):
                del st.session_state.plan
                st.rerun()
        
        st.markdown("---")
        
        # Display the plan
        display_learning_plan(plan)


if __name__ == "__main__":
    main()
