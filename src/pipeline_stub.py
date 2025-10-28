class Pipeline:
    def ingest(self, s3_key: str) -> dict:
        return {"status": "queued", "key": s3_key}
    def extract(self, key: str) -> dict:
        return {"status": "extracted", "fields": {"amount": 123.45}}
    def classify(self, fields: dict) -> dict:
        return {"status": "classified", "label": "invoice"}
