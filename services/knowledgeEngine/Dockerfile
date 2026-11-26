FROM python:3.15.2-slim
WORKDIR /app
COPY pyproject.toml uv.lock ./
COPY src ./src
RUN pip install --no-cache-dir uv && uv sync --frozen --no-dev
ENV PATH="/app/.venv/bin:$PATH"
CMD ["uvicorn", "knowledge_engine.main:app", "--host", "0.0.0.0", "--port", "8080"]
