import logging

from fastapi import FastAPI

from hello import HelloWorld

logger = logging.getLogger(__name__)

app = FastAPI()


@app.get("/hello")
def hello(name: str = "World"):
    message = HelloWorld().greet(name)
    logger.info("Served /hello for name=%s", name)
    return {"message": message}


@app.get("/health")
def health():
    return {"status": "ok"}
