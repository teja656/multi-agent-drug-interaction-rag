# Deployment Guide (Free)

## Hugging Face Spaces
1. New Space, SDK Gradio
2. Copy requirements.txt
3. Use app.py wrapper that runs setup then build_ui()

## Render
Build: pip install -r requirements.txt && python run.py --setup-only
Start: uvicorn backend.main:app --host 0.0.0.0 --port \n
## Colab
Open notebooks/Colab_Setup.ipynb
