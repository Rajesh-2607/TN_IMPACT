import React, { useState } from 'react';
import {
  Box,
  Typography,
  Button,
  FormGroup,
  FormControlLabel,
  Checkbox,
  Paper,
  CircularProgress,
  Alert
} from '@mui/material';
import { AutoAwesome as AIIcon } from '@mui/icons-material';
import axios from 'axios';

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';

interface TestCaseGenerationProps {
  documentId: string;
  onGenerated: (testCases: any[]) => void;
  onBack: () => void;
}

const TestCaseGeneration: React.FC<TestCaseGenerationProps> = ({
  documentId,
  onGenerated,
  onBack
}) => {
  const [generating, setGenerating] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [testTypes, setTestTypes] = useState({
    positive: true,
    negative: true,
    boundary: true,
    error_handling: true
  });
  const [testLevels, setTestLevels] = useState({
    unit: false,
    integration: true,
    e2e: true
  });

  const handleGenerate = async () => {
    setGenerating(true);
    setError(null);
    try {
      const response = await axios.post(`${API_BASE_URL}/api/v1/testcases/generate`, {
        document_id: documentId,
        test_levels: Object.keys(testLevels).filter(key => testLevels[key as keyof typeof testLevels]),
        test_types: Object.keys(testTypes).filter(key => testTypes[key as keyof typeof testTypes]),
        coverage: 'comprehensive'
      });

      onGenerated(response.data.test_cases);
    } catch (err: any) {
      setError(err.response?.data?.detail || 'Failed to generate test cases. Please try again.');
    } finally {
      setGenerating(false);
    }
  };

  return (
    <Box>
      <Typography variant="h5" gutterBottom>
        Configure Test Generation
      </Typography>
      <Typography variant="body2" color="text.secondary" sx={{ mb: 3 }}>
        Select the types and levels of test cases you want to generate
      </Typography>

      <Paper sx={{ p: 3, mb: 3 }}>
        <Typography variant="h6" gutterBottom>
          Test Types
        </Typography>
        <FormGroup>
          <FormControlLabel
            control={
              <Checkbox
                checked={testTypes.positive}
                onChange={(e) => setTestTypes({ ...testTypes, positive: e.target.checked })}
              />
            }
            label="Positive Tests (Happy Path)"
          />
          <FormControlLabel
            control={
              <Checkbox
                checked={testTypes.negative}
                onChange={(e) => setTestTypes({ ...testTypes, negative: e.target.checked })}
              />
            }
            label="Negative Tests (Invalid Inputs)"
          />
          <FormControlLabel
            control={
              <Checkbox
                checked={testTypes.boundary}
                onChange={(e) => setTestTypes({ ...testTypes, boundary: e.target.checked })}
              />
            }
            label="Boundary Tests (Edge Cases)"
          />
          <FormControlLabel
            control={
              <Checkbox
                checked={testTypes.error_handling}
                onChange={(e) => setTestTypes({ ...testTypes, error_handling: e.target.checked })}
              />
            }
            label="Error Handling Tests"
          />
        </FormGroup>
      </Paper>

      <Paper sx={{ p: 3, mb: 3 }}>
        <Typography variant="h6" gutterBottom>
          Test Levels
        </Typography>
        <FormGroup>
          <FormControlLabel
            control={
              <Checkbox
                checked={testLevels.unit}
                onChange={(e) => setTestLevels({ ...testLevels, unit: e.target.checked })}
              />
            }
            label="Unit Tests"
          />
          <FormControlLabel
            control={
              <Checkbox
                checked={testLevels.integration}
                onChange={(e) => setTestLevels({ ...testLevels, integration: e.target.checked })}
              />
            }
            label="Integration Tests"
          />
          <FormControlLabel
            control={
              <Checkbox
                checked={testLevels.e2e}
                onChange={(e) => setTestLevels({ ...testLevels, e2e: e.target.checked })}
              />
            }
            label="End-to-End Tests"
          />
        </FormGroup>
      </Paper>

      {generating && (
        <Alert severity="info" icon={<CircularProgress size={20} />} sx={{ mb: 2 }}>
          <Typography variant="body2">
            AI is generating comprehensive test cases... This may take a minute.
          </Typography>
        </Alert>
      )}

      {error && (
        <Alert severity="error" sx={{ mb: 2 }}>
          {error}
        </Alert>
      )}

      <Box sx={{ display: 'flex', gap: 2, mt: 3 }}>
        <Button onClick={onBack} disabled={generating}>
          Back
        </Button>
        <Button
          variant="contained"
          onClick={handleGenerate}
          disabled={generating}
          startIcon={<AIIcon />}
        >
          {generating ? 'Generating...' : 'Generate Test Cases'}
        </Button>
      </Box>
    </Box>
  );
};

export default TestCaseGeneration;
