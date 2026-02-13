# Deployment Guide: GitHub + AWS Lightsail

This guide walks you through uploading your Intelligent Accessibility Assistant to GitHub and deploying it on AWS Lightsail.

## Prerequisites

- Git installed
- GitHub account
- AWS account with CLI configured
- Docker installed (for local testing)

## Part 1: Upload to GitHub

### 1. Initialize Git Repository

```bash
cd "c:\Users\jafar.ibrahim\Amazon Q\Intelligent Accessibility Agent"
git init
git add .
git commit -m "Initial commit: Intelligent Accessibility Assistant"
```

### 2. Create GitHub Repository

1. Go to [GitHub](https://github.com) and click "New repository"
2. Name: `intelligent-accessibility-assistant`
3. Description: "AI-enhanced accessibility testing framework"
4. Make it public (or private if preferred)
5. Don't initialize with README (you already have one)

### 3. Push to GitHub

```bash
git remote add origin https://github.com/YOUR_USERNAME/intelligent-accessibility-assistant.git
git branch -M main
git push -u origin main
```

## Part 2: Deploy to AWS Lightsail

### Option A: Manual Deployment

#### 1. Install AWS CLI

```bash
# Windows
curl "https://awscli.amazonaws.com/AWSCLIV2.msi" -o "AWSCLIV2.msi"
msiexec /i AWSCLIV2.msi

# Configure AWS CLI
aws configure
```

#### 2. Create Lightsail Container Service

```bash
aws lightsail create-container-service \
    --service-name iaa-service \
    --power nano \
    --scale 1 \
    --tags key=Project,value=IAA
```

#### 3. Build and Deploy

```bash
# Build Docker image
docker build -t iaa:latest .

# Push to Lightsail
aws lightsail push-container-image \
    --service-name iaa-service \
    --label iaa-container \
    --image iaa:latest

# Deploy (create deployment.json first)
aws lightsail create-container-service-deployment \
    --service-name iaa-service \
    --cli-input-json file://deployment.json
```

### Option B: Automated GitHub Actions Deployment

#### 1. Set GitHub Secrets

Go to your GitHub repository → Settings → Secrets and variables → Actions

Add these secrets:
- `AWS_ACCESS_KEY_ID`: Your AWS access key
- `AWS_SECRET_ACCESS_KEY`: Your AWS secret key

#### 2. Push Changes

The deployment will trigger automatically on push to main branch:

```bash
git add .
git commit -m "Add deployment configuration"
git push origin main
```

## Part 3: Configuration

### Environment Variables

Set these in your Lightsail container:

```bash
PYTHONPATH=/app/src
PORT=8000
```

### Scaling Options

| Power | vCPUs | RAM | Price/month |
|-------|-------|-----|-------------|
| nano  | 0.25  | 0.5GB | $7 |
| micro | 0.5   | 1GB   | $10 |
| small | 1     | 2GB   | $20 |
| medium| 2     | 4GB   | $40 |
| large | 4     | 8GB   | $80 |

### Custom Domain (Optional)

1. In Lightsail console, go to your container service
2. Click "Custom domains" tab
3. Add your domain and create SSL certificate

## Part 4: Monitoring & Maintenance

### Health Checks

Your service includes a health endpoint at `/health`

### Logs

View logs in AWS Lightsail console or via CLI:

```bash
aws lightsail get-container-log \
    --service-name iaa-service \
    --container-name iaa-container
```

### Updates

Push to GitHub main branch to trigger automatic deployment.

## Part 5: Cost Optimization

### Estimated Monthly Costs

- **Nano instance**: $7/month (good for testing)
- **Micro instance**: $10/month (recommended for production)
- **Data transfer**: First 1TB free

### Scaling Strategy

1. Start with nano for testing
2. Monitor CPU/memory usage
3. Scale up if needed
4. Use multiple containers for high availability

## Troubleshooting

### Common Issues

1. **Build fails**: Check Dockerfile syntax
2. **Container won't start**: Check logs for Python import errors
3. **Health check fails**: Verify port 8000 is exposed
4. **Slow performance**: Upgrade to micro or small instance

### Debug Commands

```bash
# Check service status
aws lightsail get-container-services --service-name iaa-service

# View logs
aws lightsail get-container-log --service-name iaa-service --container-name iaa-container

# Test locally
docker run -p 8000:8000 iaa:latest
```

## Security Best Practices

1. Use IAM roles with minimal permissions
2. Enable HTTPS with SSL certificate
3. Regularly update dependencies
4. Monitor access logs
5. Use private repositories for sensitive code

## Next Steps

1. Set up monitoring with CloudWatch
2. Configure backup strategy
3. Implement CI/CD pipeline improvements
4. Add custom domain
5. Scale based on usage

---

**Your service will be available at**: `https://iaa-service.REGION.cs.amazonlightsail.com`

Replace `REGION` with your AWS region (e.g., `us-east-1`).