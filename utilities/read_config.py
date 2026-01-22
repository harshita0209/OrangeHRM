import configparser

config=configparser.ConfigParser()
config.read("configurations\config.ini")

class ReadConfig:

    @staticmethod
    def get_url():
        url=config.get('common values', 'base_url')
        return url

    @staticmethod
    def get_browser():
        browser = config.get('common values', 'browser')
        return browser
    
    @staticmethod
    def get_email():
        email=config.get('credentials','email')
        return email
    
    @staticmethod
    def get_password():
        password=config.get('credentials','password')
        return password