# 🎓 Personalised Learning Path Generator

**Built with ROMA Framework | Powered by Llama 3.1 70B via Fireworks AI**

An intelligent multi-agent system that generates comprehensive, personalized 4-week learning plans for any topic. Built using the ROMA (Recursive Open Meta-Agent) framework with three specialized AI agents working in coordination.

## ✨ Features

- 🎯 **Personalized Curriculum**: Tailored to your skill level (Beginner, Intermediate, Advanced)
- 📚 **Curated Resources**: 16 hand-picked learning materials per plan
- 📅 **4-Week Structure**: Organized weekly modules with clear objectives
- 💪 **Practice Exercises**: Hands-on projects for each week
- 🏆 **Milestone Tracking**: Clear goals and achievements
- 🌐 **Beautiful Web Interface**: Modern, responsive UI with real-time progress
- ⚡ **Fast Generation**: Complete plans in 30-60 seconds
- 💡 **Study Tips**: Personalized guidance for effective learning

## 🏗️ ROMA Architecture

This project showcases ROMA's multi-agent pattern:

```
User Input → Planner → Executor (4x) → Aggregator → Complete Plan
```

- **Planner Agent**: Breaks down topics into 4-week curriculum
- **Executor Agent**: Generates resources for each week (runs 4 times)
- **Aggregator Agent**: Synthesizes everything into cohesive plan

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- pip package manager
- Internet connection for API calls

### Installation

**1. Clone the repository**
```bash
git clone <repository-url>
cd learning-path-generator
```

**2. Install dependencies**
```bash
pip install -r requirements.txt
```

**3. Get your Fireworks AI API key**
- Visit [Fireworks AI](https://fireworks.ai/)
- Sign up for a free account
- Navigate to API Keys section
- Create a new API key

**4. Configure environment**
```bash
# Copy the example environment file
cp .env.example .env

# Edit .env and add your API key
FIREWORKS_API_KEY=your_actual_api_key_here
```

### Running the Application

**Option 1: Web Interface (Recommended)**
```bash
python app_gradio.py
```
- Opens automatically at `http://127.0.0.1:7860`
- Modern, user-friendly interface
- Real-time progress tracking
- Visual output formatting

**Option 2: Command Line Interface**
```bash
python main.py
```
- Interactive terminal experience
- Rich formatting and colors
- Progress indicators

**Option 3: Streamlit Interface**
```bash
streamlit run app_streamlit.py
```
- Alternative web interface
- Opens at `http://localhost:8501`

## 📱 Demo

### Web Interface
- Clean, modern UI
- Real-time progress tracking
- Quick example topics
- Beautiful formatted output

### Example Topics to Try
- Python Programming (Beginner)
- Machine Learning (Intermediate)
- Web Development (Beginner)
- Deep Learning (Advanced)

## 📊 Technical Details

### Technology Stack

| Component | Technology | Purpose |
|-----------|-----------|---------|
| **Framework** | ROMA | Multi-agent orchestration |
| **LLM Interface** | DSPy 2.4+ | Structured LLM programming |
| **Language Model** | Llama 3.1 70B | Plan generation via Fireworks AI |
| **Web UI** | Gradio 4.0+ | Primary web interface |
| **Alt Web UI** | Streamlit 1.28+ | Alternative interface |
| **CLI** | Typer + Rich | Terminal interface |
| **Config** | python-dotenv | Environment management |
| **Validation** | Pydantic 2.0+ | Data validation |

### Performance Metrics

- **API Calls**: ~6 calls per complete plan
- **Generation Time**: 30-60 seconds average
- **Resources per Plan**: 16 curated learning materials
- **Plan Structure**: 4 weeks with detailed breakdown
- **Cost**: Minimal (using Fireworks AI free tier)

### Project Structure

```
learning-path-generator/
├── agents/
│   ├── __init__.py
│   ├── planner.py          # Curriculum planning agent
│   ├── executor.py         # Resource generation agent
│   └── aggregator.py       # Plan synthesis agent
├── orchestrator.py         # Multi-agent coordinator
├── app_gradio.py          # Gradio web interface
├── app_streamlit.py       # Streamlit web interface
├── main.py                # CLI application
├── demo.py                # Quick demo script
├── test_example.py        # Example tests
├── requirements.txt       # Python dependencies
├── .env.example          # Environment template
├── .gitignore            # Git ignore rules
└── docs/
    ├── README.md
    ├── QUICKSTART.md
    ├── ARCHITECTURE.md
    ├── GUI_GUIDE.md
    └── FIREWORKS_SETUP.md
```

## 🎓 For Sentient Team

This project demonstrates:
- ✅ ROMA's Plan-Execute-Aggregate pattern
- ✅ Multi-agent coordination
- ✅ DSPy module implementation
- ✅ Production-ready code structure
- ✅ Clean, maintainable architecture

**Key Features:**
- Proper agent separation
- Reusable modules
- Error handling
- Progress tracking
- Beautiful UI/UX

## 📖 Documentation

Comprehensive guides available:

- **[QUICKSTART.md](QUICKSTART.md)** - Get started in 5 minutes
- **[ARCHITECTURE.md](ARCHITECTURE.md)** - Deep dive into system design
- **[GUI_GUIDE.md](GUI_GUIDE.md)** - Web interface user guide
- **[FIREWORKS_SETUP.md](FIREWORKS_SETUP.md)** - API setup instructions

## 🔧 Troubleshooting

### Common Issues

**"No API Key Found" Error**
- Ensure `.env` file exists in project root
- Check `FIREWORKS_API_KEY` is set correctly
- Restart the application after adding the key

**Slow Generation**
- Normal for first run (model initialization)
- Check internet connection
- Verify Fireworks AI service status

**Import Errors**
- Run `pip install -r requirements.txt` again
- Ensure Python 3.8+ is installed
- Try creating a fresh virtual environment

## 🤝 Contributing

This project was built as a demonstration of the ROMA framework for Sentient Foundation. Contributions, issues, and feature requests are welcome!

## 📄 License

MIT License - feel free to use this project for learning and development.

## 👨‍💻 Author

**Krishna**  
Built for Sentient Foundation

## 🙏 Acknowledgments

- **Sentient Foundation** - For the ROMA framework and Dobby model
- **Fireworks AI** - For providing fast LLM inference
- **DSPy Team** - For the excellent LLM programming framework
- **Gradio Team** - For the beautiful web interface framework

---

**⭐ If you find this project useful, please consider giving it a star!**
