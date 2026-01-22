import logging

class LogGen:
    @staticmethod
    def loggen():
        logging.basicConfig(level=logging.INFO,filename=".//logs//logfile.log",
                            format="%(asctime)s - %(levelname)s - %(message)s",
                            force=True,
                            )
        logger=logging.getLogger()
        return logger