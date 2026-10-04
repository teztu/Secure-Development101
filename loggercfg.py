# myapp.py
import logging
from pathlib import Path

#logger setup

Path(".logs").mkdir(parents=True, exist_ok=True)
logging.basicConfig(filename='.logs/logs.log', level=logging.INFO,
                    format = "%(asctime)s - %(name)s - %(levelname)s \n ------ %(message)s -----\n", encoding="utf-8",
                    datefmt="%I:%M:%S %p"
                    )


#helper
def get_logger(name: str = "voting_app"):
    logging.info('Start')

    #logger.info("Admin registered: %s", admin_reg_data.email)
    logging.info('Finished')
    return logging.getLogger(name)



