#!/bin/bash

# Build the Docker image
echo "Building Docker image..."
docker build -t composite .

# Run the container
echo "Running container..."
docker run -p 8080:8080 composite