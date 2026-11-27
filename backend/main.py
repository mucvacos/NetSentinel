from fastapi import FastAPI

app = FastAPI(
    title="NetSentinel",
    description="Network monitoring and security analysis",
    version="0.1.0",
)


@app.get("/")
def root():
    return {"message": "NetSentinel is running"}


@app.get("/health")
def health():
    return {"status": "healthy"}
