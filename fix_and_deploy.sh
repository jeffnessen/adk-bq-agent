#!/bin/bash

# Exit on error
set -e

# Set the correct project
echo "Setting the active project to lms-demo-jn1"
gcloud config set project lms-demo-jn1

# Enable required APIs
echo "Enabling Cloud Resource Manager and Vertex AI APIs..."
gcloud services enable cloudresourcemanager.googleapis.com aiplatform.googleapis.com

# Run the deployment script
./deploy.sh
