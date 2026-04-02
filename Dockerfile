# 1. Start with a lightweight Python 3.10 image
FROM python:3.10-slim

# 2. Hugging Face Spaces runs as a non-root user. This sets that up safely.
RUN useradd -m -u 1000 user
USER user
ENV PATH="/home/user/.local/bin:$PATH"

# 3. Set the working directory
WORKDIR /app

# 4. Copy your requirements file first
COPY --chown=user requirements.txt .

# 5. Install all the heavy machine learning libraries
RUN pip install --no-cache-dir -r requirements.txt

# 6. Copy your actual code (main.py, ai_engine.py, etc.)
COPY --chown=user . .

# 7. Expose the specific port Hugging Face demands
EXPOSE 7860

# 8. The command to start your FastAPI server
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "7860"]
