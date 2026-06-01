from omegaconf import DictConfig as Config

def create_empty_conf() -> Config:
    return Config({})