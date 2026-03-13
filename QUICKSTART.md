# AI TestGen - Quick Start Guide

## Prerequisites

Before you begin, ensure you have the following installed:

- **Python 3.9+** - [Download](https://www.python.org/downloads/)
- **Node.js 18+** and npm - [Download](https://nodejs.org/)
- **Git** - [Download](https://git-scm.com/)
- **LLM API Key** - Get from [OpenAI](https://platform.openai.com/) or [Google AI](https://ai.google.dev/)

---

## Quick Setup (5 Minutes)

### Step 1: Clone the Repository

```bash
git clone https://github.com/yourusername/ai-testgen.git
cd ai-testgen
```

### Step 2: Set Up Backend

```bash
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Configure environment
copy .env.example .env
# Edit .env and add your LLM API key:
# OPENAI_API_KEY=your-api-key-here
```

### Step 3: Set Up Frontend

```bash
cd ../frontend

# Install dependencies
npm install

# Configure environment
copy .env.example .env.local
# Edit .env.local:
# VITE_API_URL=http://localhost:8000
```

### Step 4: Run the Application

**Terminal 1 - Start Backend:**
```bash
cd backend
python -m uvicorn main:app --reload
```

Backend will run on: http://localhost:8000

**Terminal 2 - Start Frontend:**
```bash
cd frontend
npm run dev
```

Frontend will run on: http://localhost:3000

---

## Your First Test Generation

1. **Open your browser** and navigate to http://localhost:3000

2. **Upload a Requirement Document**
   - Drag and drop your BRD, SRS, or user story document (PDF, Word, or Text)
   - AI will automatically analyze and extract requirements

3. **Review Extracted Requirements**
   - Review the features and requirements identified by AI
   - Make any necessary adjustments
   - Click "Generate Test Cases"

4. **Configure Test Generation**
   - Select test types: Positive, Negative, Boundary, Error Handling
   - Select test levels: Unit, Integration, End-to-End
   - Click "Generate Test Cases"

5. **Review Generated Test Cases**
   - AI will generate comprehensive test cases with:
     - Test steps
     - Expected results
     - Test data
     - Preconditions
   - Export to Excel if needed

6. **Generate Automation Scripts**
   - Select your framework (Selenium, Playwright, Cypress, etc.)
   - Select your programming language (Python, JavaScript, Java, etc.)
   - Click "Generate Scripts"
   - Download the generated automation scripts as a ZIP file

---

## Configuration Options

### Backend Configuration (.env)

```env
# LLM Provider (choose one)
LLM_PROVIDER=openai  # Options: openai, google, azure

# OpenAI
OPENAI_API_KEY=sk-your-api-key-here
OPENAI_MODEL=gpt-4

# Google AI
GOOGLE_API_KEY=your-google-ai-key
GOOGLE_MODEL=gemini-pro

# File Upload
MAX_FILE_SIZE=10485760  # 10MB
SUPPORTED_FORMATS=pdf,docx,txt,md,json
```

### Frontend Configuration (.env.local)

```env
VITE_API_URL=http://localhost:8000
```

---

## Supported Document Formats

- **PDF** (.pdf) - Business requirement documents
- **Word** (.docx) - SRS documents, specifications
- **Text** (.txt) - Plain text requirements
- **Markdown** (.md) - Markdown-formatted specs
- **JSON** (.json) - OpenAPI/Swagger API specifications
- **YAML** (.yaml, .yml) - API specs

---

## Supported Test Frameworks

### Web Testing
- **Selenium** (Python, Java, JavaScript, C#)
- **Playwright** (Python, JavaScript, TypeScript)
- **Cypress** (JavaScript, TypeScript)
- **WebdriverIO** (JavaScript, TypeScript)

### API Testing
- **REST Assured** (Java)
- **Pytest with Requests** (Python)
- **Postman/Newman** scripts

### Mobile Testing
- **Appium** (Python, Java, JavaScript)

---

## Example Usage

### Upload a BRD for Login Feature

Create a file called `login-requirements.txt`:

```
Feature: User Login

Description:
User should be able to login using email and password.

Business Rules:
- Email must be in valid format (user@domain.com)
- Password must be at least 8 characters
- Account locks after 3 consecutive failed attempts
- Session expires after 30 minutes of inactivity

Acceptance Criteria:
1. Given valid credentials, user can login successfully
2. Given invalid email format, show validation error  
3. Given wrong password 3 times, lock account
4. Given locked account, show appropriate error message
```

Upload this file and AI TestGen will:
1. Extract requirements
2. Generate 10-15 comprehensive test cases
3. Generate executable automation scripts

---

## Troubleshooting

### Backend Issues

**Issue:** Module not found errors
```bash
# Solution: Reinstall dependencies
pip install -r requirements.txt
```

**Issue:** LLM API errors
```bash
# Solution: Verify your API key in .env
# Check API key is valid and has credits
```

### Frontend Issues

**Issue:** npm install fails
```bash
# Solution: Clear cache and reinstall
npm cache clean --force
npm install
```

**Issue:** Cannot connect to backend
```bash
# Solution: Verify backend is running on port 8000
# Check VITE_API_URL in .env.local
```

---

## Next Steps

1. **Read the Full Documentation:** Check [Readme.md](Readme.md) for detailed information

2. **Explore Advanced Features:**
   - Requirement change detection
   - Traceability matrix generation
   - Export to test management tools (JIRA, Azure DevOps)
   - CI/CD integration

3. **Customize:**
   - Add custom test templates
   - Integrate with your test framework
   - Configure enterprise security settings

4. **Join the Community:**
   - Report issues on GitHub
   - Contribute improvements
   - Share your experience

---

## Support

For questions or issues:
- **Documentation:** [Full Documentation](Readme.md)
- **GitHub Issues:** [Submit an Issue](https://github.com/yourusername/ai-testgen/issues)
- **Email:** aitestgen@example.com

---

**Project:** TNI26071 - TN-IMPACT 2026  
**Venue:** KIT (Kalaignar Karunanidhi Institute of Technology)  
**Date:** March 14, 2026

**Built with AI for Software Testing Excellence! 🚀**
