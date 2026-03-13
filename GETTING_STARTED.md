# AI TestGen - Getting Started Guide

## Project Overview

**Project ID:** TNI26071  
**Event:** TN-IMPACT @ KIT (Kalaignar Karunanidhi Institute of Technology)  
**Date:** March 14, 2026

AI TestGen is an AI-powered system that automatically converts software requirement documents into structured test cases and executable automation scripts, significantly reducing manual testing effort.

---

## Installation Instructions

### Option 1: Quick Install (Recommended)

#### Windows

```powershell
# 1. Clone repository
git clone https://github.com/yourusername/ai-testgen.git
cd ai-testgen

# 2. Setup backend
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
# Edit .env and add your OpenAI API key

# 3. Setup frontend (new terminal)
cd ..\frontend
npm install
copy .env.example .env.local

# 4. Run backend (Terminal 1)
cd ..\backend
venv\Scripts\activate
python -m uvicorn main:app --reload

# 5. Run frontend (Terminal 2)
cd ..\frontend
npm run dev
```

#### Mac/Linux

```bash
# 1. Clone repository
git clone https://github.com/yourusername/ai-testgen.git
cd ai-testgen

# 2. Setup backend
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
# Edit .env and add your OpenAI API key

# 3. Setup frontend (new terminal)
cd ../frontend
npm install
cp .env.example .env.local

# 4. Run backend (Terminal 1)
cd ../backend
source venv/bin/activate
uvicorn main:app --reload

# 5. Run frontend (Terminal 2)
cd ../frontend
npm run dev
```

### Option 2: Docker Setup

```bash
# Build and run with Docker Compose
docker-compose up -d

# Access the application
# Frontend: http://localhost:3000
# Backend API: http://localhost:8000
# API Docs: http://localhost:8000/docs
```

---

## Configuration

### 1. Get Your LLM API Key

#### OpenAI (Recommended)
1. Go to https://platform.openai.com/
2. Sign up or log in
3. Navigate to API Keys
4. Create a new API key
5. Copy the key (starts with `sk-`)

#### Google AI
1. Go to https://ai.google.dev/
2. Get API access
3. Create an API key

### 2. Configure Backend

Edit `backend/.env`:

```env
# Choose your LLM provider
LLM_PROVIDER=openai

# Add your API key
OPENAI_API_KEY=sk-your-actual-api-key-here
OPENAI_MODEL=gpt-4

# OR for Google AI
# LLM_PROVIDER=google
# GOOGLE_API_KEY=your-google-key
# GOOGLE_MODEL=gemini-pro
```

### 3. Configure Frontend

Edit `frontend/.env.local`:

```env
VITE_API_URL=http://localhost:8000
```

---

## Usage Workflow

### Step 1: Start the Application

1. Start backend server (Terminal 1):
   ```bash
   cd backend
   python -m uvicorn main:app --reload
   ```

2. Start frontend (Terminal 2):
   ```bash
   cd frontend
   npm run dev
   ```

3. Open browser: http://localhost:3000

### Step 2: Upload Requirements

1. Click or drag-drop your requirement document
2. Supported formats: PDF, Word, Text, Markdown, JSON
3. Wait for AI analysis (30-60 seconds)

### Step 3: Review Requirements

1. AI extracts and structures all requirements
2. Review features, business rules, acceptance criteria
3. Edit if needed
4. Click "Generate Test Cases"

### Step 4: Configure Test Generation

Select:
- **Test Types:** Positive, Negative, Boundary, Error Handling
- **Test Levels:** Unit, Integration, End-to-End
- **Coverage:** Comprehensive (recommended)

Click "Generate Test Cases" (takes 1-2 minutes)

### Step 5: Review Test Cases

1. Review generated test cases
2. Each includes:
   - Test case ID
   - Scenario description
   - Preconditions
   - Step-by-step instructions
   - Expected results
   - Test data
3. Export to Excel if needed

### Step 6: Generate Automation Scripts

1. Select framework:
   - **Selenium** - Most popular, multi-language
   - **Playwright** - Modern, fast
   - **Cypress** - JavaScript E2E testing
   - **REST Assured** - API testing

2. Select language:
   - Python (recommended for beginners)
   - JavaScript/TypeScript
   - Java
   - C#

3. Click "Generate Scripts"
4. Download ZIP file with complete automation project

---

## Sample Requirement Document

Create `login-feature.txt`:

```
Feature: User Authentication - Login

Requirement ID: REQ-AUTH-001

Description:
Users must be able to log into the system using their email address and password.

Business Rules:
1. Email must be in valid format (user@domain.com)
2. Password must be at least 8 characters long
3. Password must contain at least one uppercase letter, one lowercase letter, and one number
4. Account is locked after 3 consecutive failed login attempts
5. Session expires after 30 minutes of inactivity
6. "Remember Me" option keeps user logged in for 7 days

Acceptance Criteria:
1. Given valid email and password, when user clicks login, then user is redirected to dashboard
2. Given invalid email format, when user clicks login, then error message "Please enter a valid email" is displayed
3. Given wrong password 3 times, when user clicks login 3rd time, then account is locked and message "Account locked. Contact support" is displayed
4. Given locked account, when user tries to login, then error message is displayed even with correct password

Edge Cases:
- Empty email field
- Empty password field
- SQL injection attempts
- XSS attacks in input fields
- Very long email/password (>1000 characters)
- Special characters in password
- Case sensitivity testing

Test Data:
- Valid User: testuser@example.com / SecurePass123
- Invalid Email: invalidemail.com
- Weak Password: pass
- Special Chars: test@#$%@example.com / P@ssw0rd!
```

Upload this file and AI TestGen will generate:
- 15-20 comprehensive test cases
- Complete Selenium automation scripts
- Page Object Model structure
- Test data files
- Configuration files

---

## Expected Output

### Generated Test Cases

```
TC-AUTH-001: Valid Login - Positive Test
- Preconditions: User account exists
- Steps: Navigate to login → Enter valid email → Enter valid password → Click login
- Expected: Redirect to dashboard, session created

TC-AUTH-002: Invalid Email Format - Negative Test
- Preconditions: None
- Steps: Navigate to login → Enter invalid email → Enter valid password → Click login
- Expected: Error message displayed, remain on login page

TC-AUTH-003: Account Lockout - Boundary Test
- Preconditions: User account exists
- Steps: Attempt login with wrong password 3 times
- Expected: Account locked, error message displayed

... (10+ more test cases)
```

### Generated Automation Scripts

**test_login.py** (Selenium + Python):
```python
from selenium import webdriver
from pages.login_page import LoginPage
import pytest

class TestLogin:
    def test_valid_login(self):
        driver = webdriver.Chrome()
        login_page = LoginPage(driver)
        
        login_page.navigate()
        login_page.enter_email("testuser@example.com")
        login_page.enter_password("SecurePass123")
        login_page.click_login()
        
        assert login_page.is_dashboard_displayed()
        driver.quit()

    def test_invalid_email_format(self):
        # ... (complete implementation)
```

**pages/login_page.py** (Page Object Model):
```python
class LoginPage:
    def __init__(self, driver):
        self.driver = driver
        self.email_input = (By.ID, "email")
        self.password_input = (By.ID, "password")
        self.login_button = (By.XPATH, "//button[@type='submit']")
    
    def navigate(self):
        self.driver.get("https://app.example.com/login")
    
    # ... (complete implementation)
```

Plus:
- `requirements.txt` - Dependencies
- `conftest.py` - Pytest configuration
- `README.md` - How to run tests
- Test data files

---

## Advanced Features

### 1. Export to Test Management Tools

```python
# JIRA Integration
POST /api/v1/integrations/jira/export
{
  "test_case_ids": ["TC-001", "TC-002"],
  "project_key": "PROJ",
  "issue_type": "Test"
}
```

### 2. Requirement Change Detection

When requirements are updated:
1. Upload new version
2. AI compares with original
3. Shows added/modified/removed requirements
4. Regenerates affected test cases
5. Highlights changes for review

### 3. CI/CD Integration

Generated scripts are CI/CD ready:
- Works with Jenkins, GitHub Actions, Azure Pipelines
- Includes proper exit codes
- Generates test reports
- Parallel execution support

---

## Troubleshooting

### Common Issues

**Issue:** "API key not found"
- Solution: Check `.env` file has `OPENAI_API_KEY=sk-...`
- Restart backend server

**Issue:** "Module not found" errors
- Solution: Activate virtual environment and reinstall
  ```bash
  pip install -r requirements.txt
  ```

**Issue:** Frontend can't connect to backend
- Solution: Verify backend is running on port 8000
- Check `VITE_API_URL` in frontend `.env.local`

**Issue:** Slow test generation
- Solution: Normal for comprehensive coverage
- Use GPT-3.5 instead of GPT-4 for faster (but less accurate) results

---

## Performance Tips

1. **Use GPT-4 for complex requirements** - Better understanding
2. **Use GPT-3.5 for simple requirements** - Faster and cheaper
3. **Break large documents** - Process requirements in batches
4. **Cache API responses** - Redis caching enabled by default
5. **Local LLM for sensitive data** - Use Llama 2/3 on-premises

---

## Security Best Practices

1. **Never commit .env files** - Keep API keys private
2. **Enable sensitive data scanning** - `ENABLE_SENSITIVE_DATA_SCAN=True`
3. **Auto-delete uploads** - `AUTO_DELETE_UPLOADS=True`
4. **Use on-premises LLM** - For banking, healthcare, defense
5. **Implement access control** - Add authentication layer

---

## Next Steps

1. ✅ Install and run AI TestGen
2. ✅ Upload your first requirement document
3. ✅ Generate test cases
4. ✅ Generate automation scripts
5. 📚 Explore advanced features
6. 🤝 Integrate with your workflow
7. 🚀 Scale to your team

---

## Support & Resources

- **Documentation:** [Readme.md](Readme.md)
- **Quick Start:** [QUICKSTART.md](QUICKSTART.md)
- **GitHub:** [Repository](https://github.com/yourusername/ai-testgen)
- **Issues:** [Report Bug](https://github.com/yourusername/ai-testgen/issues)

---

## Contributing

We welcome contributions! See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

---

**AI TestGen - Transforming Software Testing with AI**  
**TN-IMPACT 2026 @ KIT**  
**Project TNI26071**
