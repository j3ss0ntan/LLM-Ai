markdown
# Deployment Guide: LLM API Service

This document provides instructions for deploying the FastAPI LLM integration on a fresh Ubuntu Server.

## 1. Environment Setup

Ensure the system is updated and install the necessary Python build dependencies.

```bash
# Update package list
sudo apt update && sudo apt upgrade -y

# Install Python3 and venv module
sudo apt install python3-pip python3-venv -y

# Navigate to application directory
cd /path/to/your/app

# Create a virtual environment
python3 -m venv env

# Activate the virtual environment
source env/bin/activate

# Install required dependencies
pip install --upgrade pip
pip install fastapi uvicorn langchain-openai pydantic