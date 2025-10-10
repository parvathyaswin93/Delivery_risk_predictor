#from src.delivery_risk import logger
#logger.info("welcome to my project")

#from delivery_risk import logger
#from delivery_risk.pipeline.stage_01_data_ingestion import DataIngestionTrainingPipeline
#from delivery_risk.pipeline.stage_02_data_prepro import DataPreprocessingTrainingPipeline
#from config.configuration import ConfigurationManager
#from src.config.configuration import ConfigurationManager
#import sys, os
#sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from delivery_risk.pipeline.stage_01_data_ingestion import DataIngestionTrainingPipeline
from delivery_risk.pipeline.stage_02_data_prepro import DataPreprocessingTrainingPipeline
from delivery_risk import logger


STAGE_NAME = "Data Ingestion stage"



try:
    logger.info(f">>>>>> stage {STAGE_NAME} started <<<<<<")
    obj = DataIngestionTrainingPipeline()
    obj.main()
    logger.info(f">>>>>> stage {STAGE_NAME} completed <<<<<<\n\nx==========x")
except Exception as e:
    logger.exception(e)
    raise e


STAGE_NAME = "Data preprocessing stage"

try:
        logger.info(f">>>>> stage {STAGE_NAME} started <<<<<")
        obj = DataPreprocessingTrainingPipeline()
        obj.main()
        logger.info(f">>>>> stage {STAGE_NAME} completed <<<<<\n\nx=================x")
except Exception as e:
        logger.exception(e)
        raise e
