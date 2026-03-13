import React from 'react';
import { Box, Typography, Button, Paper, Chip, Accordion, AccordionSummary, AccordionDetails } from '@mui/material';
import { ExpandMore as ExpandIcon, Download as DownloadIcon } from '@mui/icons-material';
import axios from 'axios';

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';

interface TestCaseViewProps {
  testCases: any[];
  onNext: () => void;
  onBack: () => void;
}

const TestCaseView: React.FC<TestCaseViewProps> = ({ testCases, onNext, onBack }) => {
  const handleExport = async () => {
    try {
      const testCaseIds = testCases.map(tc => tc.test_case_id);
      const response = await axios.post(
        `${API_BASE_URL}/api/v1/testcases/export/excel`,
        testCaseIds,
        { params: { include_traceability: true }, responseType: 'blob' }
      );
      const url = window.URL.createObjectURL(new Blob([response.data]));
      const link = document.createElement('a');
      link.href = url;
      link.setAttribute('download', 'test_cases.xlsx');
      document.body.appendChild(link);
      link.click();
      link.remove();
      window.URL.revokeObjectURL(url);
    } catch {
      // Silently fail export — user can retry
    }
  };

  return (
    <Box>
      <Typography variant="h5" gutterBottom>
        Generated Test Cases
      </Typography>
      <Typography variant="body2" color="text.secondary" sx={{ mb: 3 }}>
        Review the AI-generated test cases. You can proceed to generate automation scripts.
      </Typography>

      <Paper sx={{ p: 2, mb: 2 }}>
        <Typography variant="h6">
          Total: {testCases.length} Test Cases
        </Typography>
      </Paper>

      {testCases.map((tc, index) => (
        <Accordion key={index}>
          <AccordionSummary expandIcon={<ExpandIcon />}>
            <Box sx={{ display: 'flex', alignItems: 'center', gap: 1, flexGrow: 1 }}>
              <Chip label={tc.test_case_id} size="small" color="primary" />
              <Chip label={tc.test_type} size="small" />
              <Chip label={tc.priority} size="small" color="secondary" />
              <Typography>{tc.title}</Typography>
            </Box>
          </AccordionSummary>
          <AccordionDetails>
            <Typography variant="subtitle2" gutterBottom>
              Scenario:
            </Typography>
            <Typography variant="body2" sx={{ mb: 2 }}>
              {tc.scenario}
            </Typography>

            <Typography variant="subtitle2" gutterBottom>
              Test Steps:
            </Typography>
            {tc.test_steps?.map((step: any, idx: number) => (
              <Typography key={idx} variant="body2" sx={{ mb: 1 }}>
                {step.step_number}. {step.action}
              </Typography>
            ))}

            <Typography variant="subtitle2" gutterBottom sx={{ mt: 2 }}>
              Expected Result:
            </Typography>
            <Typography variant="body2">
              {tc.expected_result}
            </Typography>
          </AccordionDetails>
        </Accordion>
      ))}

      <Box sx={{ display: 'flex', gap: 2, mt: 3 }}>
        <Button onClick={onBack}>Back</Button>
        <Button variant="outlined" startIcon={<DownloadIcon />} onClick={handleExport}>
          Export to Excel
        </Button>
        <Button variant="contained" onClick={onNext}>
          Generate Automation Scripts
        </Button>
      </Box>
    </Box>
  );
};

export default TestCaseView;
