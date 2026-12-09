# SauceDemo Automated Testing – CI/CD Pipeline

## 1. Project Introduction

This project focuses on automated software testing and Continuous Integration/Continuous Deployment (CI/CD) using the SauceDemo demo shopping website.

The main objective is to automate important functionalities of an e-commerce website using Selenium WebDriver and Pytest. A total of 15 independent test cases have been developed to verify login, product management, shopping cart, checkout, sorting, and other website functionalities.

GitHub Actions is used to automatically execute the test cases whenever code is pushed to the main branch or a pull request is created targeting the main branch. After successful testing, the HTML test report is deployed to GitHub Pages.

## 2. Project Objectives

- Automate website testing using Selenium WebDriver.
- Develop 15 independent test cases using Pytest.
- Verify both valid and invalid user interactions.
- Generate an HTML report containing test results.
- Configure a CI/CD pipeline using GitHub Actions.
- Automatically execute tests whenever code changes are pushed.
- Prevent deployment when automated tests fail.
- Publish successful test reports using GitHub Pages.

## 3. Tools and Technologies

| Tool | Purpose |
|---|---|
| Python 3.14 | Programming language |
| Selenium WebDriver | Browser automation |
| Pytest | Automated test execution |
| pytest-html | HTML test report generation |
| Google Chrome | Browser used for testing |
| Git | Version control |
| GitHub | Source code repository |
| GitHub Actions | CI/CD automation |
| GitHub Pages | HTML report deployment |
| Visual Studio Code | Development environment |

## 4. Application Under Test

**Website:** https://www.saucedemo.com/

SauceDemo is a demonstration shopping website used for practicing and testing e-commerce functionalities.

**Test credentials:**

- Username: `standard_user`
- Password: `secret_sauce`

## 5. Project Structure

```text
Assignment4-CICD/
│
├── .github/
│   └── workflows/
│       └── ci-cd.yml
│
├── test/
│   ├── conftest.py
│   └── test_saucedemo.py
│
├── Reports/
│
├── Screenshots/
│
├── .gitignore
├── Readme.md
├── pytest.ini
└── requirements.txt
```

### Folder and File Description

- `.github/workflows/ci-cd.yml`: Contains the GitHub Actions CI/CD workflow.
- `test/conftest.py`: Contains browser setup, fixtures, and failure screenshot functionality.
- `test/test_saucedemo.py`: Contains all 15 automated test cases.
- `Reports/`: Stores generated HTML test reports.
- `Screenshots/`: Stores screenshots captured when tests fail.
- `.gitignore`: Excludes unnecessary files from Git.
- `pytest.ini`: Contains Pytest configuration.
- `requirements.txt`: Contains the required Python dependencies.

## 6. Installation and Setup

### Prerequisites

- Python installed.
- Google Chrome browser installed.
- Git installed.
- Visual Studio Code installed.

### Step 1: Clone the repository

```bash
git clone https://github.com/Mariyamsalman/Assignment4-CICD.git
```

### Step 2: Open the project directory

```bash
cd Assignment4-CICD
```

### Step 3: Create a virtual environment

```bash
py -m venv venv
```

### Step 4: Activate the virtual environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 5: Install dependencies

```bash
pip install -r requirements.txt
```

## 7. Running Automated Tests

To execute all 15 test cases, run:

```bash
pytest test/ -v
```

To generate an HTML test report, run:

```bash
pytest test/ -v --html=Reports/report.html --self-contained-html
```

The generated report can be opened in a browser using:

```powershell
start Reports\report.html
```

The report displays the executed test cases and their results, including passed and failed tests.

## 8. Test Cases

A total of 15 independent automated test cases have been implemented.

| Test ID | Test Case | Expected Result |
|---|---|---|
| TC01 | Valid Login | User successfully logs in and reaches the inventory page. |
| TC02 | Invalid Password | An error message is displayed for incorrect login credentials. |
| TC03 | Add Product to Cart | Selected product appears in the shopping cart with quantity 1. |
| TC04 | Remove Product from Cart | Selected product is successfully removed from the cart. |
| TC05 | Checkout with Missing Field | An appropriate validation error is displayed. |
| TC06 | Complete Checkout | Order is successfully completed and confirmation is displayed. |
| TC07 | Locked Out Account | Login is rejected and a locked-out error message is displayed. |
| TC08 | Login and Logout | User successfully logs in and logs out. |
| TC09 | Product Details | Correct product name and price are displayed on the product details page. |
| TC10 | Sort Price Low to High | Products are arranged in ascending price order. |
| TC11 | Sort Name Z to A | Products are arranged in descending alphabetical order. |
| TC12 | Add Two Products | Both selected products appear in the cart. |
| TC13 | Continue Shopping | User returns to inventory while cart contents remain saved. |
| TC14 | Checkout Price Calculation | Subtotal, tax, and total are calculated correctly. |
| TC15 | Cancel Checkout | User returns to the cart and the selected product remains there. |

## 9. Test Automation and Browser Configuration

The project uses Selenium WebDriver to interact with the SauceDemo website.

The browser is initialized through Pytest fixtures in `conftest.py`.

Each test receives its own browser session. The browser is closed after test execution.

The project also uses explicit waits to ensure that elements are available before interactions take place.

For GitHub Actions, Chrome runs in headless mode so tests can execute without opening a visible browser window.

If a test fails, the configured Pytest hook attempts to capture a screenshot in the `Screenshots/` directory.

## 10. CI/CD Pipeline Using GitHub Actions

The project uses GitHub Actions to automate testing and report deployment.

The workflow is configured to execute on:

- Pushes to the `main` branch.
- Pull requests targeting the `main` branch.

### Pipeline Stages

**Stage 1: Checkout Repository**

GitHub Actions downloads the project source code.

**Stage 2: Set Up Python**

The workflow configures Python 3.14.

**Stage 3: Set Up Chrome**

Chrome is configured for automated browser testing.

**Stage 4: Install Dependencies**

Required Python packages are installed using `requirements.txt`.

**Stage 5: Run Automated Tests**

Pytest executes all 15 test cases in headless browser mode and generates an HTML report.

**Stage 6: Upload Test Report and Screenshots**

The generated report and failure screenshots are uploaded as GitHub Actions artifacts.

**Stage 7: Deploy Test Report**

If the test job succeeds and the workflow was triggered by a push to `main`, the deployment job publishes the report using GitHub Pages.

The deployment job depends on the successful completion of the test job. Therefore, deployment is skipped if automated testing fails.

## 11. Baseline Successful Execution

The initial successful pipeline execution is used as the baseline.

**Expected result:**

- Total test cases: 15
- Passed: 15
- Failed: 0
- Test job: Successful
- Deployment job: Successful

**Baseline Commit SHA:** [Add baseline commit SHA]

**Baseline GitHub Actions Run:** [Add successful workflow run URL]

**Baseline Report URL:** https://mariyamsalman.github.io/Assignment4-CICD/

## 12. Intentional Failure Experiment

To verify that the CI/CD pipeline correctly handles failures, an incorrect assertion was temporarily added to TC01.

The following assertion was used:

```python
assert 1 == 2
```

Since this condition is false, TC01 failed during automated execution.

**Expected pipeline behavior:**

- The test job fails.
- The HTML report is still uploaded as an artifact.
- The deployment job is skipped.
- The previously deployed GitHub Pages report remains available.

This experiment demonstrates that the pipeline prevents deployment when automated tests fail.

**Failure Commit SHA:** [Add failure commit SHA]

**Failed GitHub Actions Run:** [Add failed workflow run URL]

**Failure Evidence:** [Add screenshot or describe the saved screenshot]

## 13. Restoration of the Correct Code

After the failure experiment, the incorrect assertion was removed from TC01.

The complete test suite was executed again to verify that the original functionality was restored.

**Expected result:**

- Total test cases: 15
- Passed: 15
- Failed: 0
- Test job: Successful
- Deployment job: Successful

The restored version was pushed to the `main` branch, triggering another successful CI/CD execution.

**Restored Commit SHA:** [Add restored commit SHA]

**Restored GitHub Actions Run:** [Add restored workflow run URL]

**Updated GitHub Pages Report:** https://mariyamsalman.github.io/Assignment4-CICD/

## 14. GitHub Repository and Deployment Links

**GitHub Repository:**

https://github.com/Mariyamsalman/Assignment4-CICD

**GitHub Pages:**

https://mariyamsalman.github.io/Assignment4-CICD/

**GitHub Actions:**

https://github.com/Mariyamsalman/Assignment4-CICD/actions

## 15. Conclusion

This project demonstrates the implementation of automated software testing and a CI/CD pipeline using Selenium WebDriver, Pytest, GitHub Actions, and GitHub Pages.

Fifteen independent test cases were developed to verify the major functionalities of the SauceDemo website.

The CI/CD pipeline automatically executes these tests whenever changes are pushed to the main branch or a pull request targets the main branch. It also generates HTML test reports and deploys them after successful execution.

The intentional failure experiment demonstrates that the pipeline detects an unsuccessful test and prevents deployment. After restoring the correct code, all 15 test cases pass again and the report is successfully deployed.

Overall, this project provides practical experience with browser automation, test reporting, version control, continuous integration, and continuous deployment.
