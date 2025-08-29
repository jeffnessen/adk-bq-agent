#!/bin/bash

# Exit on error
set -e

# Install dependencies
pip install -r requirements.txt

# Run the deployment script
python deploy.py
