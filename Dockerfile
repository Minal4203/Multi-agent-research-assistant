# Lightweight container for web deployment (FastAPI + UVicorn)
FROM python:3.11-slim

WORKDIR /app

# Install runtime deps
RUN pip install --no-cache-dir "ag2[openai]" fastapi uvicorn

# Copy source
COPY . /app

# Expose web port
EXPOSE 8000

# Start server
CMD ["uvicorn", "autogen_assistant.server:app", "--host", "0.0.0.0", "--port", "8000"]

