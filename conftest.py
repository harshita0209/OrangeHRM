import pytest
from selenium import webdriver
from utilities.read_config import ReadConfig
import time

@pytest.fixture
def setup(request):
    base_url= ReadConfig.get_url()
    browser=request.config.getoption("--browser")
    if browser == 'chrome':
        driver =webdriver.Chrome()
    elif browser =='firefox':
        driver =webdriver.Firefox()
    elif browser == 'edge':
        driver=webdriver.Edge()
    else:
        raise ValueError(" Unsupported Browser ")
        
    driver.get(base_url)
    driver.maximize_window()
    yield driver
    driver.quit()

def pytest_addoption(parser): ######## This will get the value from CLI/Hook
    parser.addoption("--browser") #######“Accept a command-line argument called --browser”

def pytest_metadata(metadata):
    metadata["Project Name"] = "OrangeHRM"
    metadata["Module Name"] = "HRM"
    metadata["Environment"] = "QA"
    metadata["Tester"] = "Harshita"
    metadata.pop("Packages", None)
    metadata.pop("Plugins", None)
    metadata.pop("JAVA_HOME", None)

