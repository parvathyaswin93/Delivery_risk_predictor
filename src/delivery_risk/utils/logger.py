import logging
import os



# Create logs directory
os.makedirs("logs", exist_ok=True)

# Setup logger
logging.basicConfig(
    filename=os.path.join("logs", "pipeline.log"),
    format="%(asctime)s - %(levelname)s - %(message)s",
    level=logging.INFO
)

logger = logging.getLogger("delivery_risk_predictor")
