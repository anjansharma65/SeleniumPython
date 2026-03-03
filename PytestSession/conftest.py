import os

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from webdriver_manager.firefox import GeckoDriverManager
from webdriver_manager.chrome import ChromeDriverManager

driver = None

def pytest_addoption(parser):
    parser.addoption("--browser_name", action="store", default="chrome", help='browser selection')

@pytest.fixture(scope="function")
def browserInstance(request):
    global driver
    browser_name = request.config.getoption("--browser_name")
    service_obj = Service()
    if browser_name == "chrome":
        service_obj = ChromeService(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service_obj)
        driver.implicitly_wait(10)
    elif browser_name == "firefox":
        service_obj = FirefoxService(GeckoDriverManager().install())
        driver = webdriver.Firefox(service=service_obj)

    driver.implicitly_wait(10)
    driver.get("https://rahulshettyacademy.com/loginpagePractise/")
    yield driver
    driver.close()


@pytest.fixture(scope="function")
def driver(request):
    options = Options()
    options.add_argument("--start-maximized")
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)
    driver.implicitly_wait(10)
    if request.instance:
        request.instance.driver = driver
    print("Browser started")
    yield driver
    driver.quit()
    print("Browser stopped")

@pytest.fixture()
def dataLoad():
    print("User profile data has been loaded")
    return ["Anjan","Sharma","anjansharma@gmail.com"]

@pytest.fixture(params=["chrome","Firefox","IE"])
def crossBrowser(request):
    return request.param

@pytest.hookimpl( hookwrapper=True )
def pytest_runtest_makereport(item):
    """
        Extends the PyTest Plugin to take and embed screenshot in html report, whenever test fails.
        :param item:
        """
    pytest_html = item.config.pluginmanager.getplugin( 'html' )
    outcome = yield
    report = outcome.get_result()
    extra = getattr( report, 'extra', [] )

    if report.when == 'call' or report.when == "setup":
        xfail = hasattr( report, 'wasxfail' )
        if (report.skipped and xfail) or (report.failed and not xfail):
            reports_dir = os.path.join( os.path.dirname( __file__ ), 'reports' )
            file_name = os.path.join( reports_dir, report.nodeid.replace( "::", "_" ) + ".png" )
            print( "file name is " + file_name )
            _capture_screenshot( file_name )
            if file_name:
                html = '<div><img src="%s" alt="screenshot" style="width:304px;height:228px;" ' \
                       'onclick="window.open(this.src)" align="right"/></div>' % file_name
                extra.append( pytest_html.extras.html( html ) )
        report.extras = extra


def _capture_screenshot(file_name):
    driver.get_screenshot_as_file(file_name)