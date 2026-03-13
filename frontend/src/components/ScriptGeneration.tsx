import React, { useState } from 'react';
import {
  Box,
  Typography,
  Button,
  FormControl,
  InputLabel,
  Select,
  MenuItem,
  Paper,
  CircularProgress,
  Alert,
  Chip
} from '@mui/material';
import { Download as DownloadIcon, Code as CodeIcon, CheckCircle as SuccessIcon } from '@mui/icons-material';
import axios from 'axios';

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';

interface ScriptGenerationProps {
  testCases: any[];
  onBack: () => void;
  onReset: () => void;
}

const ScriptGeneration: React.FC<ScriptGenerationProps> = ({ testCases, onBack, onReset }) => {
  const [framework, setFramework] = useState('selenium');
  const [language, setLanguage] = useState('python');
  const [generating, setGenerating] = useState(false);
  const [generated, setGenerated] = useState(false);
  const [downloadUrl, setDownloadUrl] = useState('');
  const [error, setError] = useState<string | null>(null);

  const handleGenerate = async () => {
    setGenerating(true);
    setError(null);
    try {
      const testCaseIds = testCases.map(tc => tc.test_case_id);
      const response = await axios.post(`${API_BASE_URL}/api/v1/scripts/generate`, {
        test_case_ids: testCaseIds,
        framework,
        language,
        pattern: 'page_object',
        include_setup: true
      });

      setDownloadUrl(response.data.download_url);
      setGenerated(true);
    } catch (err: any) {
      setError(err.response?.data?.detail || 'Failed to generate scripts. Please try again.');
    } finally {
      setGenerating(false);
    }
  };

  const handleDownload = () => {
    window.open(`${API_BASE_URL}${downloadUrl}`, '_blank');
  };

  return (
    <Box>
      <Typography variant="h5" gutterBottom>
        Generate Automation Scripts
      </Typography>
      <Typography variant="body2" color="text.secondary" sx={{ mb: 3 }}>
        Select your preferred framework and language for automation scripts
      </Typography>

      <Paper sx={{ p: 3, mb: 3 }}>
        <Typography variant="h6" gutterBottom>
          Configuration
        </Typography>

        <FormControl fullWidth sx={{ mb: 2 }}>
          <InputLabel>Framework</InputLabel>
          <Select value={framework} label="Framework" onChange={(e) => setFramework(e.target.value)}>
            <MenuItem value="selenium">Selenium (Web Automation)</MenuItem>
            <MenuItem value="playwright">Playwright (Modern Web Testing)</MenuItem>
            <MenuItem value="cypress">Cypress (JavaScript E2E)</MenuItem>
            <MenuItem value="rest_assured">REST Assured (API Testing)</MenuItem>
            <MenuItem value="appium">Appium (Mobile Testing)</MenuItem>
          </Select>
        </FormControl>

        <FormControl fullWidth>
          <InputLabel>Programming Language</InputLabel>
          <Select value={language} label="Programming Language" onChange={(e) => setLanguage(e.target.value)}>
            <MenuItem value="python">Python</MenuItem>
            <MenuItem value="javascript">JavaScript</MenuItem>
            <MenuItem value="typescript">TypeScript</MenuItem>
            <MenuItem value="java">Java</MenuItem>
            <MenuItem value="csharp">C#</MenuItem>
          </Select>
        </FormControl>

        <Box sx={{ mt: 2 }}>
          <Typography variant="caption" color="text.secondary">
            Scripts will include:
          </Typography>
          <Box sx={{ display: 'flex', gap: 1, mt: 1, flexWrap: 'wrap' }}>
            <Chip label="Page Object Model" size="small" />
            <Chip label="Setup & Teardown" size="small" />
            <Chip label="Assertions" size="small" />
            <Chip label="Test Data" size="small" />
            <Chip label="Configuration Files" size="small" />
          </Box>
        </Box>
      </Paper>

      {generating && (
        <Alert severity="info" icon={<CircularProgress size={20} />} sx={{ mb: 2 }}>
          <Typography variant="body2">
            Generating {testCases.length} automation scripts... Please wait.
          </Typography>
        </Alert>
      )}

      {error && (
        <Alert severity="error" sx={{ mb: 2 }}>
          {error}
        </Alert>
      )}

      {generated && (
        <Alert severity="success" icon={<SuccessIcon />} sx={{ mb: 2 }}>
          <Typography variant="body2">
            Automation scripts generated successfully!
          </Typography>
          <Button
            variant="outlined"
            size="small"
            startIcon={<DownloadIcon />}
            onClick={handleDownload}
            sx={{ mt: 1 }}
          >
            Download Scripts (ZIP)
          </Button>
        </Alert>
      )}

      <Box sx={{ display: 'flex', gap: 2, mt: 3 }}>
        <Button onClick={onBack} disabled={generating}>
          Back
        </Button>
        {!generated ? (
          <Button
            variant="contained"
            onClick={handleGenerate}
            disabled={generating}
            startIcon={<CodeIcon />}
          >
            {generating ? 'Generating...' : 'Generate Scripts'}
          </Button>
        ) : (
          <Button variant="outlined" onClick={onReset}>
            Start New Generation
          </Button>
        )}
      </Box>
    </Box>
  );
};

export default ScriptGeneration;
