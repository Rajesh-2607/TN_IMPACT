# AI TestGen – AI Powered Test Case & Automation Script Generator

**Project ID:** TNI26071  
**Event:** TN-IMPACT @ KIT (Kalaignar Karunanidhi Institute of Technology)  
**Event Date:** 14-03-2026

AI TestGen is a Generative AI powered system that automatically converts software requirement documents into structured test cases and executable automation scripts.

The system uses Large Language Models (LLMs) to analyze requirement documents such as Business Requirement Documents (BRD), Software Requirement Specifications (SRS), user stories, and API specifications, and generates comprehensive test cases along with automation scripts compatible with popular testing frameworks.

This helps QA teams reduce manual effort, improve test coverage, accelerate testing cycles, and focus on exploratory testing and complex scenarios.

---

## Problem Statement

Software testing cycles are hindered by slow, manual test case creation and automation script development. Today, test engineers manually read business requirement documents and write test cases and automation scripts by hand. 

### Key Challenges:

* **Time-consuming manual effort:** Reading BRDs, SRS, user stories and writing test cases manually
* **Skill dependency:** Quality highly dependent on individual tester experience
* **Incomplete coverage:** Missing edge cases, boundary conditions, or negative scenarios
* **Duplicated effort:** Rewriting test cases when requirements change
* **Slow automation:** Manual script development delays regression testing
* **Poor traceability:** Difficulty linking tests back to requirements
* **Delayed releases:** Extended testing cycles impact time-to-market

### Solution:

AI TestGen solves this problem by using Generative AI/LLMs to interpret business requirement documents and automatically generate:

1. **Human-readable test scenarios** with comprehensive coverage
2. **Structured test cases** (positive, negative, boundary, error-handling)
3. **Executable automation scripts** compatible with existing frameworks
4. **Test data sets** and parameterization
5. **Requirement-to-test traceability** mapping

---

## Functional Requirements

### 1. Requirement Ingestion and Understanding

* **Multi-format support:** Parse PDF, Word, Excel, Markdown, JSON (API specs), plain text
* **Natural language processing:** Identify features, workflows, business rules, and edge conditions
* **Entity extraction:** Extract fields, roles, preconditions, data types, validation rules
* **Component mapping:** Map requirements to System Under Test (SUT) components
* **API specification parsing:** Support OpenAPI/Swagger, Postman collections

### 2. Test Case Generation

* **Comprehensive coverage:** Positive, negative, boundary, error-handling test scenarios
* **Multiple test levels:** Unit, integration, end-to-end, regression suites
* **Traceability:** Link each test case back to specific requirement IDs
* **Test data generation:** Create realistic test data sets and edge case values
* **Non-functional hints:** Basic performance and security test suggestions where applicable

### 3. Automation Script Generation

* **Framework support:** 
  - Web: Selenium, Playwright, Cypress
  - API: REST Assured, Postman scripts, pytest
  - Mobile: Appium
* **Language support:** Python, JavaScript/TypeScript, Java, C#
* **Best practices:** Page Object Model, screen objects, modular design
* **Parameterization:** Data-driven test structure with hooks
* **Setup/Teardown:** Pre and post-test configurations

### 4. Iteration and Maintenance

* **Requirement change detection:** Regenerate tests when requirements update
* **Diff analysis:** Highlight added, removed, or modified test cases
* **Interactive refinement:** Support prompts like "add boundary tests for field X"
* **Version control:** Track test generation history and changes

### 5. Integration and Export

* **ALM/Test Management:** Export to JIRA, Azure DevOps, TestRail, qTest
* **CI/CD integration:** Generate pipeline-ready test scripts
* **Version control:** Git-compatible output structure
* **Multiple formats:** Excel, CSV, JSON, XML, HTML reports

---

## Key Features

* ✅ **AI-Powered Analysis:** Uses advanced LLMs to understand complex requirements
* ✅ **Multi-Source Input:** Supports BRD, SRS, user stories, API specs, UI flows
* ✅ **Complete Test Generation:** Scenarios, test cases, test data, and automation scripts
* ✅ **Framework Agnostic:** Generate scripts for your existing test framework
* ✅ **Human-in-the-Loop:** AI suggests, humans review and refine
* ✅ **Traceability Matrix:** Automatic requirement-to-test mapping
* ✅ **Change Management:** Regenerate tests when requirements evolve
* ✅ **Secure and Private:** On-premises or controlled cloud deployment options
* ✅ **DevOps Ready:** Integrate with existing ALM and CI/CD pipelines

---

## System Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                        User Interface Layer                      │
│  (Web Dashboard, CLI, IDE Plugins, API Gateway)                 │
└────────────────────────┬────────────────────────────────────────┘
                         │
┌────────────────────────▼────────────────────────────────────────┐
│                   Document Processing Layer                      │
│  • PDF Parser  • Word Parser  • API Spec Parser                │
│  • Text Extraction  • Structure Recognition                     │
└────────────────────────┬────────────────────────────────────────┘
                         │
┌────────────────────────▼────────────────────────────────────────┐
│                  AI/LLM Processing Layer                         │
│  • Requirement Understanding  • Entity Extraction               │
│  • Feature Identification  • Workflow Analysis                  │
│  • Rule Inference  • Test Strategy Planning                     │
└────────────────────────┬────────────────────────────────────────┘
                         │
         ┌───────────────┴───────────────┐
         │                               │
┌────────▼─────────┐           ┌────────▼──────────┐
│  Test Case       │           │  Automation       │
│  Generator       │           │  Script Generator │
│                  │           │                   │
│ • Scenarios      │           │ • Framework Code  │
│ • Test Steps     │           │ • Locators        │
│ • Test Data      │           │ • Assertions      │
│ • Expected       │           │ • Setup/Teardown  │
│   Results        │           │                   │
└────────┬─────────┘           └────────┬──────────┘
         │                               │
         └───────────────┬───────────────┘
                         │
┌────────────────────────▼────────────────────────────────────────┐
│                    Output & Integration Layer                    │
│  • Export to ALM Tools  • CI/CD Integration                     │
│  • Version Control  • Report Generation                         │
└─────────────────────────────────────────────────────────────────┘
```

---

## System Workflow

**Step 1: Document Upload**  
User uploads requirement documents (BRD, SRS, user stories, API specs) through web interface or API

↓

**Step 2: Document Parsing**  
System extracts text, tables, diagrams, and structure from documents using specialized parsers

↓

**Step 3: AI Analysis**  
LLM analyzes requirements to identify:
- Features and functionalities
- Business rules and validation logic
- User workflows and user journeys
- Data entities and relationships
- Edge cases and error conditions
- Integration points and dependencies

↓

**Step 4: Test Strategy**  
AI generates test strategy including:
- Test levels (unit, integration, E2E)
- Test types (functional, boundary, negative)
- Priority and risk assessment
- Coverage matrix

↓

**Step 5: Test Case Generation**  
System generates structured test cases with:
- Test case ID and traceability
- Preconditions and setup requirements
- Detailed test steps
- Test data and inputs
- Expected results and assertions
- Postconditions

↓

**Step 6: Automation Script Generation**  
Based on test cases, generate executable automation scripts:
- Select appropriate framework and language
- Generate locator strategies
- Create page objects/screen objects
- Add data parameterization
- Include setup and teardown code

↓

**Step 7: Review and Refinement**  
Human testers review, refine, and approve:
- Validate test case accuracy
- Adjust automation script details
- Add custom logic if needed
- Approve for execution

↓

**Step 8: Export and Integration**  
Export results to:
- Test management tools (JIRA, Azure DevOps, TestRail)
- Version control systems (Git)
- CI/CD pipelines
- Test execution frameworks

---

## Example

### Input Requirement

**Feature:** User Login  
**Requirement ID:** REQ-AUTH-001

**Description:**  
User should be able to login using email and password.

**Business Rules:**
* Email must be in valid format (user@domain.com)
* Password must be at least 8 characters
* Password must contain at least one uppercase, one lowercase, one number
* Account locks after 3 consecutive failed attempts
* Session expires after 30 minutes of inactivity
* Successful login redirects to dashboard

**Acceptance Criteria:**
1. Given valid credentials, user can login successfully
2. Given invalid email format, show validation error
3. Given wrong password 3 times, lock account
4. Given locked account, show appropriate error message

---

### Generated Test Cases

**Test Case ID:** TC-AUTH-001  
**Requirement ID:** REQ-AUTH-001  
**Scenario:** Valid Login - Positive Test  
**Priority:** High

**Preconditions:**
- User account exists and is active
- User credentials are valid

**Test Steps:**
1. Navigate to login page (https://app.example.com/login)
2. Enter valid email: "testuser@example.com"
3. Enter valid password: "Test@123"
4. Click "Login" button

**Expected Result:**
- User is authenticated successfully
- User is redirected to dashboard (/dashboard)
- Welcome message displays user's name
- Session token is created

**Test Data:**
- Email: testuser@example.com
- Password: Test@123

---

**Test Case ID:** TC-AUTH-002  
**Requirement ID:** REQ-AUTH-001  
**Scenario:** Invalid Email Format - Negative Test  
**Priority:** High

**Test Steps:**
1. Navigate to login page
2. Enter invalid email: "invalidemail.com"
3. Enter valid password: "Test@123"
4. Click "Login" button

**Expected Result:**
- Validation error appears: "Please enter a valid email address"
- Login button remains disabled or form is not submitted
- User remains on login page

---

**Test Case ID:** TC-AUTH-003  
**Requirement ID:** REQ-AUTH-001  
**Scenario:** Account Lockout - Boundary Test  
**Priority:** High

**Test Steps:**
1. Navigate to login page
2. Enter valid email: "testuser@example.com"
3. Enter wrong password: "WrongPass123"
4. Click "Login" button
5. Repeat steps 3-4 two more times (total 3 failed attempts)

**Expected Result:**
- After 3rd failed attempt, account is locked
- Error message: "Account locked due to multiple failed login attempts. Please contact support."
- Subsequent login attempts with correct password also fail
- Account status in database shows "LOCKED"

---

### Generated Automation Script (Selenium - Python)

```python
# test_login.py
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import pytest

class LoginPage:
    """Page Object Model for Login Page"""
    
    def __init__(self, driver):
        self.driver = driver
        self.url = "https://app.example.com/login"
        
        # Locators
        self.email_input = (By.ID, "email")
        self.password_input = (By.ID, "password")
        self.login_button = (By.XPATH, "//button[@type='submit']")
        self.error_message = (By.CLASS_NAME, "error-message")
        self.dashboard_header = (By.XPATH, "//h1[contains(text(),'Dashboard')]")
    
    def navigate(self):
        """Navigate to login page"""
        self.driver.get(self.url)
    
    def enter_email(self, email):
        """Enter email address"""
        email_field = WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located(self.email_input)
        )
        email_field.clear()
        email_field.send_keys(email)
    
    def enter_password(self, password):
        """Enter password"""
        password_field = self.driver.find_element(*self.password_input)
        password_field.clear()
        password_field.send_keys(password)
    
    def click_login(self):
        """Click login button"""
        login_btn = self.driver.find_element(*self.login_button)
        login_btn.click()
    
    def get_error_message(self):
        """Get error message text"""
        error = WebDriverWait(self.driver, 5).until(
            EC.presence_of_element_located(self.error_message)
        )
        return error.text
    
    def is_dashboard_displayed(self):
        """Check if dashboard is displayed"""
        try:
            WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located(self.dashboard_header)
            )
            return True
        except:
            return False


class TestLogin:
    """Test suite for login functionality - REQ-AUTH-001"""
    
    @pytest.fixture(autouse=True)
    def setup(self):
        """Setup test environment"""
        self.driver = webdriver.Chrome()
        self.driver.maximize_window()
        self.login_page = LoginPage(self.driver)
        yield
        self.driver.quit()
    
    def test_valid_login_positive(self):
        """
        TC-AUTH-001: Valid Login - Positive Test
        Requirement: REQ-AUTH-001
        """
        # Arrange
        valid_email = "testuser@example.com"
        valid_password = "Test@123"
        
        # Act
        self.login_page.navigate()
        self.login_page.enter_email(valid_email)
        self.login_page.enter_password(valid_password)
        self.login_page.click_login()
        
        # Assert
        assert self.login_page.is_dashboard_displayed(), "User should be redirected to dashboard"
        assert "/dashboard" in self.driver.current_url, "URL should contain /dashboard"
    
    def test_invalid_email_format_negative(self):
        """
        TC-AUTH-002: Invalid Email Format - Negative Test
        Requirement: REQ-AUTH-001
        """
        # Arrange
        invalid_email = "invalidemail.com"
        valid_password = "Test@123"
        
        # Act
        self.login_page.navigate()
        self.login_page.enter_email(invalid_email)
        self.login_page.enter_password(valid_password)
        self.login_page.click_login()
        
        # Assert
        error_message = self.login_page.get_error_message()
        assert "valid email" in error_message.lower(), "Should show email validation error"
        assert "/login" in self.driver.current_url, "Should remain on login page"
    
    def test_account_lockout_boundary(self):
        """
        TC-AUTH-003: Account Lockout After 3 Failed Attempts - Boundary Test
        Requirement: REQ-AUTH-001
        """
        # Arrange
        valid_email = "testuser@example.com"
        wrong_password = "WrongPass123"
        
        # Act - Make 3 failed login attempts
        for attempt in range(3):
            self.login_page.navigate()
            self.login_page.enter_email(valid_email)
            self.login_page.enter_password(wrong_password)
            self.login_page.click_login()
        
        # Assert
        error_message = self.login_page.get_error_message()
        assert "account locked" in error_message.lower(), "Should show account locked message"
        assert "multiple failed" in error_message.lower(), "Should mention multiple failed attempts"


if __name__ == "__main__":
    pytest.main([__file__, "-v", "--html=report.html"])
```

---

### Generated API Test Script (REST Assured - Java)

```java
// LoginAPITest.java
import io.restassured.RestAssured;
import io.restassured.response.Response;
import org.testng.annotations.BeforeClass;
import org.testng.annotations.Test;
import static io.restassured.RestAssured.*;
import static org.hamcrest.Matchers.*;

/**
 * API Test Suite for Login Endpoint
 * Requirement: REQ-AUTH-001
 */
public class LoginAPITest {
    
    @BeforeClass
    public void setup() {
        RestAssured.baseURI = "https://api.example.com";
        RestAssured.basePath = "/v1/auth";
    }
    
    @Test(priority = 1, description = "TC-AUTH-001: Valid login returns 200 and token")
    public void testValidLoginPositive() {
        String requestBody = """
            {
                "email": "testuser@example.com",
                "password": "Test@123"
            }
            """;
        
        given()
            .contentType("application/json")
            .body(requestBody)
        .when()
            .post("/login")
        .then()
            .statusCode(200)
            .body("success", equalTo(true))
            .body("token", notNullValue())
            .body("user.email", equalTo("testuser@example.com"))
            .body("message", equalTo("Login successful"));
    }
    
    @Test(priority = 2, description = "TC-AUTH-002: Invalid email format returns 400")
    public void testInvalidEmailFormatNegative() {
        String requestBody = """
            {
                "email": "invalidemail.com",
                "password": "Test@123"
            }
            """;
        
        given()
            .contentType("application/json")
            .body(requestBody)
        .when()
            .post("/login")
        .then()
            .statusCode(400)
            .body("success", equalTo(false))
            .body("error", containsString("valid email"));
    }
    
    @Test(priority = 3, description = "TC-AUTH-003: Account locks after 3 failed attempts")
    public void testAccountLockoutBoundary() {
        String requestBody = """
            {
                "email": "testuser@example.com",
                "password": "WrongPass123"
            }
            """;
        
        // Make 3 failed attempts
        for (int i = 0; i < 3; i++) {
            given()
                .contentType("application/json")
                .body(requestBody)
            .when()
                .post("/login")
            .then()
                .statusCode(401);
        }
        
        // 4th attempt should return locked status
        given()
            .contentType("application/json")
            .body(requestBody)
        .when()
            .post("/login")
        .then()
            .statusCode(403)
            .body("success", equalTo(false))
            .body("error", containsString("account locked"))
            .body("error", containsString("multiple failed"));
    }
}
```

---

## Technology Stack

### Frontend Layer
* **Web Dashboard:** React.js with TypeScript
* **UI Framework:** Material-UI / Tailwind CSS
* **State Management:** Redux Toolkit / Zustand
* **File Upload:** react-dropzone
* **Code Display:** Monaco Editor / Prism.js

### Backend Layer
* **API Framework:** Python FastAPI / Node.js Express
* **Document Processing:** 
  - PyPDF2, pdfplumber (PDF parsing)
  - python-docx (Word documents)
  - openpyxl (Excel files)
  - markdown-it (Markdown parsing)
* **API Spec Parser:** prance (OpenAPI/Swagger), openapi-spec-validator

### AI/LLM Layer
* **Primary LLM Options:**
  - OpenAI GPT-4 / GPT-3.5
  - Google Gemini Pro / Gemini Ultra
  - Anthropic Claude
  - Azure OpenAI Service
* **Open Source Alternatives:**
  - Llama 2 / Llama 3 (Local/On-premises)
  - Mistral AI
  - Falcon
* **Orchestration:** LangChain / LlamaIndex
* **Vector Database:** Pinecone / Weaviate / Chroma (for RAG)

### Testing Frameworks Support
* **Web:** Selenium, Playwright, Cypress, WebdriverIO
* **API:** REST Assured, Postman/Newman, pytest, SuperTest
* **Mobile:** Appium, Detox
* **Languages:** Python, JavaScript/TypeScript, Java, C#

### Database
* **Primary:** PostgreSQL (test cases, metadata, history)
* **Document Store:** MongoDB (requirement documents)
* **Cache:** Redis (LLM response caching)

### Integration Layer
* **ALM Tools:** JIRA, Azure DevOps, TestRail APIs
* **Version Control:** Git, GitHub/GitLab APIs
* **CI/CD:** Jenkins, GitHub Actions, Azure Pipelines webhooks
* **Export Formats:** Excel (openpyxl), CSV, JSON, XML

### Deployment
* **Containerization:** Docker, Docker Compose
* **Orchestration:** Kubernetes (for production scale)
* **Cloud Options:** AWS, Azure, GCP
* **On-Premises:** Self-hosted infrastructure support

---

## Security and Privacy Considerations

### Data Protection
* **Document Security:** 
  - Encrypted document storage (AES-256)
  - Secure file upload with virus scanning
  - Auto-deletion of uploaded files after processing (configurable)
  - Access control and audit logs
  
* **Sensitive Information Handling:**
  - PII (Personally Identifiable Information) detection and masking
  - Credential scanning and removal from test data
  - Configurable data anonymization rules

### Deployment Options
* **On-Premises Deployment:**
  - Complete data sovereignty
  - No external API calls (use local LLM models)
  - Suitable for banking, healthcare, defense, government
  
* **Controlled Cloud:**
  - Private VPC deployment
  - Customer-managed encryption keys
  - Regional data residency compliance
  
* **Hybrid Model:**
  - Document processing on-premises
  - Anonymized requirement analysis in cloud

### AI Safety and Guardrails
* **Human-in-the-Loop:**
  - All generated tests are suggestions, not auto-executed
  - Mandatory review workflow before approval
  - Version control and change tracking
  
* **Quality Checks:**
  - Static analysis for generated scripts (linting)
  - Coverage gap analysis
  - Duplicate test detection
  - Best practice validation

### Compliance
* **Standards Support:**
  - GDPR compliance (EU)
  - HIPAA compliance (Healthcare)
  - SOC 2 certification readiness
  - ISO 27001 alignment

---

## Expected Outcomes and Benefits

### Time Reduction
* **60-80% faster** test case creation from requirements
* **50-70% reduction** in automation script development time
* **40-60% faster** regression suite updates when requirements change
* **30-50% reduction** in overall test preparation cycle time

### Quality Improvement
* **Enhanced Coverage:**
  - Comprehensive positive, negative, and boundary tests
  - Edge case identification that humans might miss
  - Consistent test case quality across teams
  
* **Better Traceability:**
  - Automatic requirement-to-test mapping
  - Bidirectional traceability matrix
  - Impact analysis when requirements change

### Team Productivity
* **Focus Shift:**
  - Testers spend more time on exploratory testing
  - Complex scenario design and user journey testing
  - Test result analysis and defect investigation
  - Less time on repetitive test case writing

* **Skill Development:**
  - Testers become test architects and reviewers
  - More time for learning advanced testing techniques
  - Opportunity to work on higher-value activities

### Business Impact
* **Faster Time-to-Market:**
  - Shorter testing cycles enable faster releases
  - Rapid test suite creation for new features
  - Quick adaptation to requirement changes
  
* **Cost Savings:**
  - Reduced manual labor costs
  - Lower defect leakage to production
  - Decreased maintenance effort
  
* **Risk Mitigation:**
  - More comprehensive test coverage
  - Consistent quality standards
  - Better audit trails and compliance

### Metrics for Success
* Test preparation time (hours/feature)
* Test coverage percentage
* Defect detection rate
* Time from requirement finalization to test availability
* Test maintenance effort (hours/month)
* Automation script development time

---

## Getting Started

### Prerequisites
* Python 3.9+ or Node.js 18+
* Docker and Docker Compose (optional)
* API key for LLM service (OpenAI, Google AI, or Azure OpenAI)
* Git

### Installation

#### 1. Clone the Repository
```bash
git clone https://github.com/yourusername/ai-testgen.git
cd ai-testgen
```

#### 2. Set Up Backend
```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Configure environment variables
cp .env.example .env
# Edit .env and add your LLM API key
```

#### 3. Set Up Frontend
```bash
cd frontend

# Install dependencies
npm install

# Configure environment
cp .env.example .env.local
# Edit .env.local with backend API URL
```

#### 4. Run with Docker (Alternative)
```bash
# From project root
docker-compose up -d
```

### Configuration

#### Configure LLM Provider (.env file)
```env
# Choose your LLM provider
LLM_PROVIDER=openai  # options: openai, google, azure, local

# OpenAI Configuration
OPENAI_API_KEY=your-api-key-here
OPENAI_MODEL=gpt-4

# Google AI Configuration
GOOGLE_API_KEY=your-api-key-here
GOOGLE_MODEL=gemini-pro

# Azure OpenAI Configuration
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com/
AZURE_OPENAI_API_KEY=your-key-here
AZURE_OPENAI_DEPLOYMENT=your-deployment-name

# Application Settings
MAX_FILE_SIZE=10485760  # 10MB
SUPPORTED_FORMATS=pdf,docx,txt,md,json
OUTPUT_DIRECTORY=./generated_tests
```

#### Configure Test Framework Preferences (config.yaml)
```yaml
test_generation:
  default_framework: selenium
  default_language: python
  page_object_pattern: true
  data_driven: true
  
frameworks:
  selenium:
    language: python
    test_runner: pytest
    page_object: true
  
  playwright:
    language: typescript
    test_runner: jest
  
  api_testing:
    language: java
    framework: rest-assured
    test_runner: testng
```

### Running the Application

#### Start Backend Server
```bash
cd backend
uvicorn main:app --reload --port 8000
```

#### Start Frontend Development Server
```bash
cd frontend
npm start
```

#### Access the Application
Open your browser and navigate to: `http://localhost:3000`

---

## Usage Guide

### Basic Workflow

**1. Upload Requirement Document**
- Click "Upload Document" button
- Select your BRD, SRS, or user story document (PDF, Word, or text)
- System will parse and extract requirements

**2. Review Extracted Requirements**
- System displays identified features and business rules
- Edit or add additional context if needed
- Confirm or modify requirement IDs

**3. Configure Test Generation**
- Select test levels (unit, integration, E2E)
- Choose test types (positive, negative, boundary)
- Set coverage preferences
- Select automation framework and language

**4. Generate Test Cases**
- Click "Generate Test Cases"
- AI analyzes requirements and generates comprehensive test scenarios
- Review generated test cases in the dashboard

**5. Generate Automation Scripts**
- Select test cases to automate
- Choose target framework (Selenium, Playwright, etc.)
- Click "Generate Scripts"
- Review and download generated automation code

**6. Review and Refine**
- Review generated artifacts
- Make manual adjustments if needed
- Approve test cases for execution

**7. Export and Integrate**
- Export test cases to Excel, JIRA, or TestRail
- Download automation scripts
- Integrate with your CI/CD pipeline
- Commit to version control

### Advanced Features

#### Interactive Refinement
```
Prompt: "Add boundary tests for age field with values 0, 17, 18, 65, 100"
Prompt: "Generate API tests for the new /users endpoint"
Prompt: "Create performance test hints for the search feature"
```

#### Requirement Change Management
- Upload updated requirement document
- System automatically detects changes
- Generates diff report showing impact
- Regenerates affected test cases

#### Bulk Operations
- Upload multiple requirement documents
- Batch generate test cases for all documents
- Export all tests to test management tool

---

## Project Structure

```
ai-testgen/
├── backend/
│   ├── main.py                    # FastAPI application entry point
│   ├── requirements.txt           # Python dependencies
│   ├── config.py                  # Configuration management
│   ├── parsers/                   # Document parsing modules
│   │   ├── pdf_parser.py
│   │   ├── word_parser.py
│   │   ├── api_spec_parser.py
│   │   └── text_parser.py
│   ├── ai/                        # AI/LLM integration
│   │   ├── llm_client.py
│   │   ├── prompts.py
│   │   └── requirement_analyzer.py
│   ├── generators/                # Test generation engines
│   │   ├── test_case_generator.py
│   │   ├── automation_generator.py
│   │   ├── test_data_generator.py
│   │   └── templates/             # Code templates
│   ├── integrations/              # External tool integrations
│   │   ├── jira_client.py
│   │   ├── azure_devops_client.py
│   │   └── git_client.py
│   ├── models/                    # Data models
│   │   ├── requirement.py
│   │   ├── test_case.py
│   │   └── automation_script.py
│   └── utils/                     # Utility functions
│       ├── security.py
│       ├── validators.py
│       └── exporters.py
│
├── frontend/
│   ├── package.json
│   ├── public/
│   ├── src/
│   │   ├── App.tsx
│   │   ├── components/
│   │   │   ├── DocumentUpload.tsx
│   │   │   ├── RequirementView.tsx
│   │   │   ├── TestCaseView.tsx
│   │   │   ├── ScriptViewer.tsx
│   │   │   └── Dashboard.tsx
│   │   ├── services/
│   │   │   └── api.ts
│   │   ├── store/
│   │   │   └── testStore.ts
│   │   └── utils/
│   │       └── helpers.ts
│   └── .env.local
│
├── tests/                         # Unit and integration tests
│   ├── backend/
│   └── frontend/
│
├── docs/                          # Additional documentation
│   ├── API.md
│   ├── DEPLOYMENT.md
│   ├── SECURITY.md
│   └── EXAMPLES.md
│
├── docker/
│   ├── Dockerfile.backend
│   ├── Dockerfile.frontend
│   └── docker-compose.yml
│
├── generated_tests/               # Output directory (gitignored)
│   ├── test_cases/
│   └── automation_scripts/
│
├── .gitignore
├── Readme.md
└── LICENSE
```

---

## API Documentation

### Upload Requirement Document
```http
POST /api/v1/documents/upload
Content-Type: multipart/form-data

{
  "file": <document file>,
  "project_id": "string",
  "document_type": "brd|srs|user_story|api_spec"
}

Response: {
  "document_id": "uuid",
  "status": "parsed",
  "requirements_count": 15
}
```

### Generate Test Cases
```http
POST /api/v1/testcases/generate
Content-Type: application/json

{
  "document_id": "uuid",
  "test_levels": ["unit", "integration", "e2e"],
  "test_types": ["positive", "negative", "boundary"],
  "coverage": "comprehensive"
}

Response: {
  "job_id": "uuid",
  "status": "processing",
  "estimated_time": 120
}
```

### Generate Automation Scripts
```http
POST /api/v1/scripts/generate
Content-Type: application/json

{
  "test_case_ids": ["tc_001", "tc_002"],
  "framework": "selenium",
  "language": "python",
  "pattern": "page_object"
}

Response: {
  "script_id": "uuid",
  "files": [
    "test_login.py",
    "pages/login_page.py"
  ],
  "download_url": "/api/v1/scripts/download/uuid"
}
```

---

## Future Enhancements

### Phase 2 Features
* **Visual Test Generation:** Analyze UI mockups/wireframes to generate UI tests
* **Test Execution Integration:** Direct test execution from dashboard
* **Real-time Collaboration:** Multi-user editing and review
* **Test Case Optimization:** AI-powered test suite optimization and deduplication

### Phase 3 Features
* **Self-Healing Tests:** Auto-fix broken automation scripts
* **Intelligent Test Selection:** ML-based test prioritization for CI/CD
* **Natural Language Test Authoring:** Conversational test case creation
* **Cross-Platform Testing:** Mobile and desktop app test generation

### Advanced AI Features
* **Defect Prediction:** Identify high-risk areas requiring more testing
* **Exploratory Test Suggestions:** AI-guided exploratory testing paths
* **Test Data Synthesis:** Generate realistic test data using generative AI
* **Visual Regression Testing:** Automated visual diff generation

### Enterprise Features
* **Multi-Project Support:** Manage tests across multiple projects
* **Role-Based Access Control:** Granular permissions and audit trails
* **Custom Templates:** Organization-specific test templates
* **Analytics Dashboard:** Test metrics, trends, and insights
* **Slack/Teams Integration:** Notifications and collaborative reviews

---

## Contributing

We welcome contributions! Please see our [CONTRIBUTING.md](CONTRIBUTING.md) for details.

### Development Setup
```bash
# Fork the repository
# Clone your fork
git clone https://github.com/YOUR_USERNAME/ai-testgen.git

# Create a feature branch
git checkout -b feature/your-feature-name

# Make your changes
# Run tests
pytest tests/

# Commit and push
git commit -m "Add your feature"
git push origin feature/your-feature-name

# Create a Pull Request
```

---

## License

This project is created for the TN-IMPACT Hackathon 2026 at KIT (Kalaignar Karunanidhi Institute of Technology).

For educational and demonstration purposes. See [LICENSE](LICENSE) file for more details.

---

## Team and Contact

**Project ID:** TNI26071  
**Event:** TN-IMPACT @ KIT  
**Date:** March 14, 2026

For questions, suggestions, or collaboration:
- **Email:** aitestgen@example.com
- **GitHub Issues:** [Submit an Issue](https://github.com/yourusername/ai-testgen/issues)
- **Documentation:** [Full Docs](https://aitestgen.readthedocs.io)

---

## Acknowledgments

* KIT (Kalaignar Karunanidhi Institute of Technology) for hosting TN-IMPACT 2026
* Open source community for excellent tools and libraries
* QA professionals who provided valuable feedback and requirements

---

## References

* [ISTQB Test Design Techniques](https://www.istqb.org/)
* [Selenium Documentation](https://www.selenium.dev/)
* [Playwright Documentation](https://playwright.dev/)
* [OpenAI API Documentation](https://platform.openai.com/docs)
* [Google AI Documentation](https://ai.google.dev/)
* [Test Automation Best Practices](https://testautomationpatterns.org/)

---

**Built with ❤️ for the Software Testing Community**

