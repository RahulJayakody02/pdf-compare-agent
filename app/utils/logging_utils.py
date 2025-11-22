import logging

logger = logging.getLogger("pdf_diff_agent")

def setup_logging():
    logging.basicConfig(level=logging.INFO)
    return logger
