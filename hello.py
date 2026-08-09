import logging

logger = logging.getLogger(__name__)


class HelloWorld:
    def greet(self, name="World"):
        logger.debug("Building greeting for name=%s", name)
        return f"Hello, {name}!"
