# AI Doc Intelligence
Pattern: S3 ingest → EventBridge → Lambda → Textract/Comprehend (or Bedrock) → Normalize JSON → API.

## Program Notes (TPM)
- Clear RACI for ML vs Platform vs App teams
- Traceability from acceptance criteria to model evaluation metrics
- Risks & mitigations (PII handling, drift, fallback path)
