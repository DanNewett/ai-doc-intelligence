# Risks & Controls
- **PII Exposure:** Encrypt at rest, fine-grained IAM, redact logs.
- **Model Drift:** Scheduled evaluation, baseline set, rollback conditions.
- **Throughput Spikes:** SQS buffering, DLQ, concurrency limits.
