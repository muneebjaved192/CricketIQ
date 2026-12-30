import logging
from functools import lru_cache

import pandas as pd
from fastapi import HTTPException

from backend.config import DATA_DIR

logger = logging.getLogger(__name__)


@lru_cache
def _read_csv(filename):
    return pd.read_csv(DATA_DIR / filename)


def load_csv(filename):
    try:
        return _read_csv(filename).copy()
    except (OSError, ValueError) as error:
        logger.exception("Could not load dataset %s", filename)
        raise HTTPException(
            status_code=500,
            detail=f"Dataset could not be loaded: {filename}"
        ) from error
