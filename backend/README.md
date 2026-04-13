# Habytat OS — Backend (Lambda)

## Deploy Lambda functions

1. Create virtual environment:
   python3 -m venv .venv && source .venv/bin/activate

2. Install dependencies:
   pip install -r requirements.txt

3. Package and deploy using AWS SAM:
   sam build
   sam deploy --guided

## Environment Variables (set in Lambda)
- DB_NAME: your-database-name
- DB_ARN: arn:aws:rds:region:account:cluster:habytat-db
- DB_SECRET: arn:aws:secretsmanager:region:account:secret:habytat-db
- COGNITO_CLIENT_ID: app client id
- COGNITO_USER_POOL_ID: ap-south-1_XXXXX

## Database Setup
Run schema.sql on your RDS PostgreSQL instance.
