# Selenium 4 & Pytest Automation Engineering Lab

A structured Python browser automation lab built to validate real-world UI mechanics, synchronization strategies, data-driven workflows, and client-side telemetry using **Selenium 4** and **Pytest**.

## Architecture & Modules

| Module | Technical Scope |
| :--- | :--- |
| `1_Selenium_Labs/` | WebDriver setup, locators (CSS/XPath), checkboxes, static/dynamic dropdowns, JS alerts, file uploads, implicit/explicit waits, mouse actions (hover, double/right click), windows/tabs, frames, and attribute inspection. |
| `2_Pytest_Framework/` | Test discovery, fixtures (`conftest.py`), logging integration, and HTML report generation (`test_lab1_Basics` through `test_lab9_Logs`). |
| `3_DataExtraction_openpyxl/` | Workbook parsing and spreadsheet-backed verification workflows. |
| `4_Scrolling/` | Viewport and container scroll mechanics. |
| `5_Pytest_Parametrize/` | Data-driven test execution across input matrices. |
| `6_Console_Logs/` | Browser console log capture and runtime error auditing. |
| `7_Network_Tab_Calls/` | Network call observation and request/response inspection. |
| `8_Cookies/` | Session state, cookie inspection, and persistence checks. |
| `9_Background_Color_CSS/` | Computed style and visual CSS property assertions. |
| `Logs/`, `Reports/`, `Sheets/`, `TestData/` | Execution logs, generated reports, spreadsheets, and fixture datasets. |

## Engineering Highlights
- **Deterministic Synchronization:** Explicit and implicit wait patterns paired with DOM/attribute checks to reduce flakiness.
- **Context & State Isolation:** Multi-window/tab switching, iframe navigation, alert handling, and cookie/session verification.
- **Observability & Reporting:** Structured Pytest suites with `conftest.py` fixtures, log output, HTML reports, and browser console/network diagnostics.
- **Data-Driven Readiness:** Parameterized Pytest cases and `openpyxl`-based sheet workflows.

## Execution
```bash
pip install -r requirements.txt
pytest -v --html=Reports/report.html
