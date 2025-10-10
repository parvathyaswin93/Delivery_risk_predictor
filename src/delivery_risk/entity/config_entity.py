from dataclasses import dataclass
from pathlib import Path

@dataclass
class DataIngestionConfig:
    root_dir: Path
    source_url: str
    local_data_file: Path



# For preprocessing stage
#@dataclass
#class DataPreprocessingConfig:
 #   root_dir: str
  #  raw_data_path: str
   # pickle_save: str
   # processed_data_path: Path

@dataclass
class DataPreprocessingConfig:
    root_dir: Path
    raw_data_path: Path
    pickle_save: Path
    #processed_data_path: Path


    




    

    
@dataclass
class EdaConfig:
    eda_report_path: str
    save_format: str
