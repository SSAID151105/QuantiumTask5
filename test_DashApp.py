import os
from webdriver_manager.chrome import ChromeDriverManager
driver_path = ChromeDriverManager().install()
os.environ["PATH"] += os.pathsep + os.path.dirname(driver_path)

from DashApp import app 

def test_header_is_present(dash_duo):
    dash_duo.start_server(app)
    dash_duo.wait_for_element("#header", timeout=10)

def test_chart_is_present(dash_duo):
    dash_duo.start_server(app)
    dash_duo.wait_for_element("#sales-line-chart", timeout=10)

def test_region_filter_is_present(dash_duo):
    dash_duo.start_server(app)
    dash_duo.wait_for_element("#region-filter", timeout=10)