FROM python:3.13-slim

# Install uv
RUN pip install uv

WORKDIR /flask-app

# Copy project files
COPY pyproject.toml ./
COPY . .

# Generate lock file if it doesn't exist
RUN uv lock --frozen

# Install dependencies using uv
RUN uv sync --frozen

EXPOSE 8080

CMD ["uv", "run", "gunicorn", "-b", "0.0.0.0:8080", "app:app"]
