from delivery_risk.constants import *
from delivery_risk.utils.common import read_yaml,create_directories
from delivery_risk.entity.config_entity import DataIngestionConfig,EdaConfig,DataPreprocessingConfig,ModelTrainerConfig


class ConfigurationManager:
    def __init__(
        self,
        config_filepath = CONFIG_FILE_PATH,
        params_filepath = PARAMS_FILE_PATH):

        self.config = read_yaml(config_filepath)
        self.params = read_yaml(params_filepath)

        create_directories([self.config.artifacts_root])


    def get_data_ingestion_config(self) -> DataIngestionConfig:
        config = self.config.data_ingestion

        create_directories([config.root_dir])

        data_ingestion_config = DataIngestionConfig(
            root_dir=config.root_dir,
            source_url=config.source_url,
            local_data_file=config.local_data_file,
           
        )

        return data_ingestion_config
    


    def get_eda_config(self) -> EdaConfig:
        config = self.config.eda

        create_directories([config.root_dir, config.reports_dir, config.plots_dir])

        eda_config =  EdaConfig(
            root_dir=config.root_dir,
            data_file=config.data_file,
            reports_dir=config.reports_dir,
            plots_dir=config.plots_dir
        )

        return eda_config  
    


    def get_data_preprocessing_config(self) -> DataPreprocessingConfig:
        config = self.config.data_preprocessing
        
        return DataPreprocessingConfig(
            root_dir=config.root_dir,
            raw_data_path=config.raw_data_path,
            pickle_save=config.pickle_save
        )
    
    
    def get_model_trainer_config(self) -> ModelTrainerConfig:
        config = self.config.model_trainer
        create_directories([config.root_dir, config.reports_dir, config.plots_dir])
        return ModelTrainerConfig(
            root_dir=config.root_dir,
            processed_data=config.processed_data,
            reports_dir=config.reports_dir,
            plots_dir=config.plots_dir,
            best_model_path=config.best_model_path
        )