# Architecture
- **Ingestion:** S3 object-created triggers EventBridge
- **Processing:** Lambda orchestrates Textract async jobs; SNS notifies completion
- **NLP:** Comprehend for entities; Bedrock model slot (swappable)
- **Storage:** normalized JSON to DynamoDB / OpenSearch depending on query needs
- **API:** Read-only REST for query & audit
