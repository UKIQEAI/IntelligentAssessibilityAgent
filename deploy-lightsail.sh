#!/bin/bash

# AWS Lightsail Deployment Script for IAA
# Usage: ./deploy-lightsail.sh

set -e

# Configuration
SERVICE_NAME="iaa-service"
CONTAINER_NAME="iaa-container"
IMAGE_NAME="iaa:latest"
POWER="nano"  # nano, micro, small, medium, large, xlarge
SCALE=1

echo "🚀 Deploying Intelligent Accessibility Assistant to AWS Lightsail..."

# Build and push container image
echo "📦 Building container image..."
docker build -t $IMAGE_NAME .

# Create Lightsail container service
echo "🔧 Creating Lightsail container service..."
aws lightsail create-container-service \
    --service-name $SERVICE_NAME \
    --power $POWER \
    --scale $SCALE \
    --tags key=Project,value=IAA

# Wait for service to be ready
echo "⏳ Waiting for service to be ready..."
aws lightsail get-container-services --service-name $SERVICE_NAME --query 'containerServices[0].state' --output text

# Push image to Lightsail
echo "📤 Pushing image to Lightsail..."
aws lightsail push-container-image \
    --service-name $SERVICE_NAME \
    --label $CONTAINER_NAME \
    --image $IMAGE_NAME

# Create deployment configuration
cat > deployment.json << EOF
{
  "containers": {
    "$CONTAINER_NAME": {
      "image": ":$SERVICE_NAME.$CONTAINER_NAME.1",
      "ports": {
        "8000": "HTTP"
      },
      "environment": {
        "PYTHONPATH": "/app/src"
      }
    }
  },
  "publicEndpoint": {
    "containerName": "$CONTAINER_NAME",
    "containerPort": 8000,
    "healthCheck": {
      "healthyThreshold": 2,
      "unhealthyThreshold": 2,
      "timeoutSeconds": 5,
      "intervalSeconds": 30,
      "path": "/",
      "successCodes": "200-499"
    }
  }
}
EOF

# Deploy the container
echo "🚀 Deploying container..."
aws lightsail create-container-service-deployment \
    --service-name $SERVICE_NAME \
    --cli-input-json file://deployment.json

# Clean up
rm deployment.json

echo "✅ Deployment initiated! Check status with:"
echo "aws lightsail get-container-services --service-name $SERVICE_NAME"

# Get the public URL
echo "🌐 Your service will be available at:"
aws lightsail get-container-services \
    --service-name $SERVICE_NAME \
    --query 'containerServices[0].url' \
    --output text