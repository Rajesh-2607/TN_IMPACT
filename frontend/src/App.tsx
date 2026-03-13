import React, { useState } from 'react';
import {
  Container,
  Box,
  Typography,
  AppBar,
  Toolbar,
  Button,
  Stepper,
  Step,
  StepLabel,
  Paper
} from '@mui/material';
import { AutoAwesome as AIIcon } from '@mui/icons-material';
import DocumentUpload from './components/DocumentUpload';
import RequirementView from './components/RequirementView';
import TestCaseGeneration from './components/TestCaseGeneration';
import TestCaseView from './components/TestCaseView';
import ScriptGeneration from './components/ScriptGeneration';

const steps = [
  'Upload Document',
  'Review Requirements',
  'Generate Test Cases',
  'Review Test Cases',
  'Generate Scripts'
];

function App() {
  const [activeStep, setActiveStep] = useState(0);
  const [documentId, setDocumentId] = useState<string | null>(null);
  const [requirements, setRequirements] = useState<any[]>([]);
  const [testCases, setTestCases] = useState<any[]>([]);

  const handleNext = () => {
    setActiveStep((prevActiveStep) => prevActiveStep + 1);
  };

  const handleBack = () => {
    setActiveStep((prevActiveStep) => prevActiveStep - 1);
  };

  const handleReset = () => {
    setActiveStep(0);
    setDocumentId(null);
    setRequirements([]);
    setTestCases([]);
  };

  const handleDocumentUpload = (docId: string, reqs: any[]) => {
    setDocumentId(docId);
    setRequirements(reqs);
    handleNext();
  };

  const handleTestCasesGenerated = (testCases: any[]) => {
    setTestCases(testCases);
    handleNext();
  };

  const renderStepContent = (step: number) => {
    switch (step) {
      case 0:
        return <DocumentUpload onUploadComplete={handleDocumentUpload} />;
      case 1:
        return (
          <RequirementView
            requirements={requirements}
            onNext={handleNext}
            onBack={handleBack}
          />
        );
      case 2:
        return (
          <TestCaseGeneration
            documentId={documentId!}
            onGenerated={handleTestCasesGenerated}
            onBack={handleBack}
          />
        );
      case 3:
        return (
          <TestCaseView
            testCases={testCases}
            onNext={handleNext}
            onBack={handleBack}
          />
        );
      case 4:
        return (
          <ScriptGeneration
            testCases={testCases}
            onBack={handleBack}
            onReset={handleReset}
          />
        );
      default:
        return 'Unknown step';
    }
  };

  return (
    <Box sx={{ flexGrow: 1, minHeight: '100vh', backgroundColor: '#f5f5f5' }}>
      <AppBar position="static" sx={{ backgroundColor: '#1976d2' }}>
        <Toolbar>
          <AIIcon sx={{ mr: 2 }} />
          <Typography variant="h6" component="div" sx={{ flexGrow: 1 }}>
            AI TestGen - AI Powered Test Case & Automation Generator
          </Typography>
          <Typography variant="caption" sx={{ mr: 2 }}>
            TN-IMPACT @ KIT | March 14, 2026
          </Typography>
        </Toolbar>
      </AppBar>

      <Container maxWidth="lg" sx={{ mt: 4, mb: 4 }}>
        <Paper elevation={3} sx={{ p: 3, mb: 3 }}>
          <Typography variant="h4" gutterBottom align="center">
            Transform Requirements into Test Cases & Automation Scripts
          </Typography>
          <Typography variant="body1" color="text.secondary" align="center" sx={{ mb: 3 }}>
            Upload your requirement documents and let AI generate comprehensive test cases and automation scripts
          </Typography>

          <Stepper activeStep={activeStep} sx={{ mb: 4 }}>
            {steps.map((label) => (
              <Step key={label}>
                <StepLabel>{label}</StepLabel>
              </Step>
            ))}
          </Stepper>

          {renderStepContent(activeStep)}
        </Paper>

        <Box sx={{ textAlign: 'center', mt: 4 }}>
          <Typography variant="caption" color="text.secondary">
            Project TNI26071 | AI TestGen © 2026
          </Typography>
        </Box>
      </Container>
    </Box>
  );
}

export default App;
