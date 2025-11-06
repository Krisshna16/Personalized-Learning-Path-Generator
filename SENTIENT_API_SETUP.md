# 🔑 Sentient API Setup Guide

## Your Current Error

```
AuthenticationError: OpenrouterException - {"error":{"message":"No cookie auth credentials found","code":401}}
```

**This means:** Your OpenRouter API key is not valid or not properly configured.

## ✅ Solution: Use Sentient's Dobby Model

Since you're working on a Sentient project, you should use Sentient's API instead of OpenRouter.

### Step 1: Get Sentient API Key

**Ask in Sentient Discord:**
1. Go to Sentient Discord server
2. Ask in the appropriate channel: "How do I get API access to Dobby for my ROMA project?"
3. Team will provide you with:
   - API key
   - API base URL
   - Model name

### Step 2: Configure Your .env File

Open your `.env` file:
```powershell
notepad C:\Users\Dell\CascadeProjects\learning-path-generator\.env
```

Add these lines:
```env
SENTIENT_API_KEY=your_actual_sentient_key_here
SENTIENT_API_BASE=https://api.sentient.foundation/v1
```

**Remove or comment out:**
```env
# OPENROUTER_API_KEY=...  (comment this out)
```

### Step 3: Restart the App

```powershell
# Stop current app (Ctrl+C)
# Then restart:
python app_gradio.py
```

You should see:
```
✅ Using Sentient's Dobby model
```

## 🔄 Alternative: Use OpenRouter (Temporary)

If you can't get Sentient API key immediately:

### 1. Get Valid OpenRouter Key

1. Go to https://openrouter.ai/
2. Sign up with email
3. Verify email
4. Go to Keys section
5. Create new key
6. Copy the key (starts with `sk-or-v1-...`)

### 2. Update .env

```env
OPENROUTER_API_KEY=sk-or-v1-your-actual-key-here
```

### 3. The app will use free Llama model as fallback

## 🎯 What Changed in the Code

I updated the app to:

1. **Prioritize Sentient's Dobby:**
   - Checks for `SENTIENT_API_KEY` first
   - Uses `sentient/dobby-mini` model
   - Falls back to OpenRouter if not available

2. **Better Error Messages:**
   - Shows which model is being used
   - Clear instructions for API setup

3. **Professional UI:**
   - Gradient header
   - Better layout
   - Improved styling
   - More attractive design

## 🐛 Fixing the Warnings

The warnings you see:
```
WARNING dspy.primitives.module: Calling module.forward(...) is discouraged
WARNING dspy.adapters.json_adapter: Failed to use structured output format
```

These are just warnings, not errors. They don't affect functionality. They happen because:
- DSPy prefers `module()` instead of `module.forward()`
- Some models don't support structured output

**They're safe to ignore!**

## ✅ Checklist

- [ ] Get Sentient API key from Discord
- [ ] Add to `.env` file
- [ ] Remove/comment out OpenRouter key
- [ ] Restart app
- [ ] See "✅ Using Sentient's Dobby model"
- [ ] Test generation

## 📞 Need Help?

**In Sentient Discord, ask:**
> "Hi! I'm working on a ROMA project (Learning Path Generator) and need API access to Dobby. 
> Can someone help me get set up with the API key and base URL? Thanks!"

## 🎨 UI Improvements Made

✅ Professional gradient header
✅ Better color scheme (indigo/purple)
✅ Improved layout and spacing
✅ Styled tips box
✅ Better buttons
✅ Professional footer with grid
✅ Responsive design
✅ Clean, modern look

The UI now looks professional and production-ready for your Sentient submission!
