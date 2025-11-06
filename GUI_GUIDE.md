# 🎨 GUI Interface Guide

Complete guide for running the web-based GUI interfaces.

## 🚀 Quick Start

### Step 1: Install GUI Dependencies

```powershell
cd C:\Users\Dell\CascadeProjects\learning-path-generator
pip install -r requirements.txt
```

This installs both Gradio and Streamlit.

### Step 2: Set Up API Key (if not done)

```powershell
copy .env.example .env
notepad .env
```

Add your API key:
```env
OPENROUTER_API_KEY=your_key_here
```

### Step 3: Choose Your Interface

**Option A: Gradio (Simpler, Beautiful)**
```powershell
python app_gradio.py
```

**Option B: Streamlit (More Features)**
```powershell
streamlit run app_streamlit.py
```

## 🎨 Gradio Interface

### Features
- ✅ Clean, modern design
- ✅ Real-time progress tracking
- ✅ Quick example buttons
- ✅ Mobile-friendly
- ✅ Easy to share (optional public link)

### How to Use

1. **Start the app:**
   ```powershell
   python app_gradio.py
   ```

2. **Open in browser:**
   - Automatically opens at `http://127.0.0.1:7860`
   - Or click the link in terminal

3. **Generate a plan:**
   - Enter topic (e.g., "Machine Learning")
   - Select skill level
   - Click "Generate Learning Plan"
   - Wait 30-60 seconds
   - View your plan!

4. **Try examples:**
   - Click quick example buttons
   - Instantly fills in topic and level

### Screenshots

```
┌─────────────────────────────────────────────────┐
│  🎓 Personalised Learning Path Generator        │
│  Powered by ROMA Framework                      │
├─────────────────────────────────────────────────┤
│  📝 Input                │  📚 Your Learning Plan│
│                          │                       │
│  What would you like     │  # Machine Learning   │
│  to learn?               │                       │
│  [Machine Learning___]   │  **Level:** Beginner  │
│                          │  **Duration:** 4 weeks│
│  Current Skill Level:    │                       │
│  ○ Beginner             │  ## Week 1: Intro...  │
│  ○ Intermediate         │  - Objective 1        │
│  ○ Advanced             │  - Objective 2        │
│                          │                       │
│  [🚀 Generate Plan]      │  ### Resources        │
│                          │  1. Video: ML Course  │
│  Quick Examples:         │  2. Article: Intro    │
│  [Python] [ML] [Web]     │  ...                  │
└─────────────────────────────────────────────────┘
```

### Sharing Your App

To create a public link (72 hours):

Edit `app_gradio.py` line 281:
```python
demo.launch(
    share=True,  # Change to True
    ...
)
```

You'll get a public URL like: `https://abc123.gradio.live`

## 🌊 Streamlit Interface

### Features
- ✅ Rich, interactive UI
- ✅ Export to JSON/Markdown
- ✅ Sidebar navigation
- ✅ Expandable sections
- ✅ Progress tracking
- ✅ Session state management

### How to Use

1. **Start the app:**
   ```powershell
   streamlit run app_streamlit.py
   ```

2. **Open in browser:**
   - Automatically opens at `http://localhost:8501`
   - Or click the link in terminal

3. **Generate a plan:**
   - Use sidebar to enter topic
   - Select skill level
   - Click "Generate Plan"
   - Wait for generation
   - View detailed plan

4. **Export your plan:**
   - Click "Download JSON" for data
   - Click "Download Markdown" for readable format
   - Save for future reference

### Screenshots

```
┌─────────────────────────────────────────────────┐
│  Sidebar              │  Main Content           │
├───────────────────────┼─────────────────────────┤
│  🎓 Learning Path     │  📚 MACHINE LEARNING    │
│     Generator         │                         │
│                       │  Skill: Beginner        │
│  ✅ Connected:        │  Duration: 4 weeks      │
│     OpenRouter        │  Hours: 40              │
│                       │                         │
│  📝 Create Your Plan  │  ─────────────────────  │
│                       │                         │
│  What to learn?       │  📝 Overview            │
│  [Machine Learning]   │  This plan takes you... │
│                       │                         │
│  Skill Level:         │  ─────────────────────  │
│  [Beginner ▼]         │                         │
│                       │  Week 1: Introduction   │
│  [🚀 Generate Plan]   │  Description: Learn...  │
│                       │                         │
│  ─────────────────    │  🎯 Learning Objectives │
│                       │  - Objective 1          │
│  🎯 Quick Examples    │  - Objective 2          │
│  [Python (Beginner)]  │                         │
│  [ML (Intermediate)]  │  📚 Resources           │
│  [Web Dev (Beginner)] │  ▶ 1. Video: ML Course  │
│                       │  ▶ 2. Article: Intro    │
│  ─────────────────    │  ...                    │
│                       │                         │
│  ℹ️ About             │  [📥 JSON] [📥 MD]      │
└───────────────────────┴─────────────────────────┘
```

## 🆚 Comparison

| Feature | Gradio | Streamlit |
|---------|--------|-----------|
| **Setup** | Simpler | Slightly more complex |
| **Design** | Modern, clean | Rich, customizable |
| **Speed** | Fast | Fast |
| **Sharing** | Easy public links | Requires deployment |
| **Export** | Manual copy | Built-in downloads |
| **Mobile** | Excellent | Good |
| **Customization** | Limited | Extensive |
| **Best For** | Quick demos | Production apps |

## 🎯 Which to Choose?

### Choose Gradio if:
- ✅ You want quick setup
- ✅ You need to share publicly
- ✅ You prefer simplicity
- ✅ You want mobile-first design

### Choose Streamlit if:
- ✅ You want more features
- ✅ You need export functionality
- ✅ You want extensive customization
- ✅ You're building a production app

## 🛠️ Customization

### Gradio Customization

**Change Theme:**
```python
# In app_gradio.py, line 150
with gr.Blocks(
    theme=gr.themes.Soft(
        primary_hue="green",  # Change color
        secondary_hue="orange",
    ),
    ...
)
```

**Change Port:**
```python
# Line 281
demo.launch(
    server_port=8080,  # Change port
    ...
)
```

### Streamlit Customization

**Change Theme:**

Create `.streamlit/config.toml`:
```toml
[theme]
primaryColor = "#1f77b4"
backgroundColor = "#ffffff"
secondaryBackgroundColor = "#f0f2f6"
textColor = "#262730"
font = "sans serif"
```

**Change Port:**
```powershell
streamlit run app_streamlit.py --server.port 8080
```

## 🚀 Advanced Usage

### Run on Network

**Gradio:**
```python
# In app_gradio.py
demo.launch(
    server_name="0.0.0.0",  # Allow network access
    server_port=7860
)
```

**Streamlit:**
```powershell
streamlit run app_streamlit.py --server.address 0.0.0.0
```

Then access from other devices: `http://YOUR_IP:PORT`

### Deploy to Cloud

**Gradio on Hugging Face Spaces:**
1. Create account at huggingface.co
2. Create new Space
3. Upload `app_gradio.py` and `requirements.txt`
4. Add API key as secret
5. Auto-deploys!

**Streamlit Cloud:**
1. Push code to GitHub
2. Go to streamlit.io/cloud
3. Connect repository
4. Add secrets (API keys)
5. Deploy!

## 🐛 Troubleshooting

### Port Already in Use

**Gradio:**
```python
# Change port in app_gradio.py
demo.launch(server_port=7861)  # Try different port
```

**Streamlit:**
```powershell
streamlit run app_streamlit.py --server.port 8502
```

### Can't Connect

1. Check firewall settings
2. Verify app is running
3. Try `127.0.0.1` instead of `localhost`
4. Check terminal for errors

### Slow Performance

1. Use faster models (gpt-4o-mini)
2. Enable caching: `cache=True`
3. Reduce temperature
4. Check internet speed

### API Errors

1. Verify API key in `.env`
2. Check API credits/quota
3. Test with CLI first: `python main.py`
4. Try different provider

## 📱 Mobile Access

Both interfaces work on mobile!

1. **Start app on computer**
2. **Find your IP:**
   ```powershell
   ipconfig
   # Look for IPv4 Address
   ```
3. **On mobile browser:**
   - Gradio: `http://YOUR_IP:7860`
   - Streamlit: `http://YOUR_IP:8501`

## 🎨 Screenshots & Demo

### Gradio Interface
- Clean, single-page design
- Instant feedback
- Progress indicators
- Example buttons

### Streamlit Interface
- Sidebar navigation
- Expandable resources
- Export buttons
- Rich formatting

## 💡 Tips

1. **Keep app running** while generating plans
2. **Don't close terminal** - it shows logs
3. **Refresh page** if something breaks
4. **Check terminal** for error messages
5. **Use examples** to test quickly

## 🔒 Security

### API Keys
- Never commit `.env` file
- Use environment variables
- Don't share API keys
- Rotate keys regularly

### Public Sharing
- Be careful with public links
- Monitor usage
- Set rate limits if possible
- Use authentication for production

## 📊 Performance

### Expected Times
- **Startup:** 5-10 seconds
- **Generation:** 30-60 seconds
- **Display:** Instant

### Resource Usage
- **Memory:** ~200-500 MB
- **CPU:** Low (waiting for API)
- **Network:** ~1-2 MB per plan

## 🎓 Next Steps

1. **Try both interfaces**
2. **Generate multiple plans**
3. **Customize the design**
4. **Add new features**
5. **Deploy to cloud**
6. **Share with others**

## 📚 Resources

- [Gradio Docs](https://gradio.app/docs)
- [Streamlit Docs](https://docs.streamlit.io)
- [Deployment Guide](https://docs.streamlit.io/streamlit-community-cloud/get-started)

---

**🎉 Enjoy your beautiful GUI interface!**

Run now:
```powershell
# Gradio (simpler)
python app_gradio.py

# Streamlit (more features)
streamlit run app_streamlit.py
```
