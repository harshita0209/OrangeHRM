REM For Chrome browser
REM pytest -v -s -m "sanity" testcases --browser chrome
REM pytest -v -s -m "sanity and regression" testcases --browser chrome
REM pytest -v -s -m "sanity or regression" testcases --browser chrome
REM pytest -v -s -m "regression" testcases --browser chrome

REM For Firefox browser
REM pytest -v -s -m "sanity" testcases --browser firefox
REM pytest -v -s -m "sanity and regression" testcases --browser firefox
REM pytest -v -s -m "sanity or regression" testcases --browser firefox
pytest -v -s -m "regression" testcases --browser firefox