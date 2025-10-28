# Sequence Flows
1. Upload document → S3
2. EventBridge rule → Lambda
3. Start Textract job → SNS callback
4. Parse results → Normalize JSON
5. Persist → DynamoDB
6. Query via API (audit logged)
