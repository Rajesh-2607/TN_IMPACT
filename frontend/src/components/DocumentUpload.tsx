import React, { useCallback, useState } from 'react';
import { useDropzone } from 'react-dropzone';
import {
  Box,
  Paper,
  Typography,
  Button,
  CircularProgress,
  Alert,
  Chip,
  List,
  ListItem,
  ListItemText
} from '@mui/material';
import {
  CloudUpload as UploadIcon,
  Description as FileIcon,
  CheckCircle as SuccessIcon
} from '@mui/icons-material';
import axios from 'axios';

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';

interface DocumentUploadProps {
  onUploadComplete: (documentId: string, requirements: any[]) => void;
}

const DocumentUpload: React.FC<DocumentUploadProps> = ({ onUploadComplete }) => {
  const [uploading, setUploading] = useState(false);
  const [uploadedFile, setUploadedFile] = useState<File | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [success, setSuccess] = useState(false);

  const onDrop = useCallback(async (acceptedFiles: File[]) => {
    const file = acceptedFiles[0];
    if (!file) return;

    setUploadedFile(file);
    setUploading(true);
    setError(null);
    setSuccess(false);

    try {
      const formData = new FormData();
      formData.append('file', file);
      formData.append('document_type', 'brd');

      const response = await axios.post(
        `${API_BASE_URL}/api/v1/documents/upload`,
        formData,
        {
          headers: {
            'Content-Type': 'multipart/form-data',
          },
        }
      );

      setSuccess(true);
      setTimeout(() => {
        onUploadComplete(response.data.document_id, response.data.requirements);
      }, 1500);
    } catch (err: any) {
      setError(err.response?.data?.detail || 'Failed to upload document');
    } finally {
      setUploading(false);
    }
  }, [onUploadComplete]);

  const { getRootProps, getInputProps, isDragActive } = useDropzone({
    onDrop,
    accept: {
      'application/pdf': ['.pdf'],
      'application/vnd.openxmlformats-officedocument.wordprocessingml.document': ['.docx'],
      'text/plain': ['.txt'],
      'text/markdown': ['.md'],
      'application/json': ['.json']
    },
    maxFiles: 1,
    multiple: false
  });

  return (
    <Box>
      <Paper
        {...getRootProps()}
        elevation={0}
        sx={{
          p: 6,
          textAlign: 'center',
          border: '2px dashed',
          borderColor: isDragActive ? 'primary.main' : 'grey.300',
          backgroundColor: isDragActive ? 'action.hover' : 'background.paper',
          cursor: 'pointer',
          transition: 'all 0.3s',
          '&:hover': {
            borderColor: 'primary.main',
            backgroundColor: 'action.hover'
          }
        }}
      >
        <input {...getInputProps()} />
        <UploadIcon sx={{ fontSize: 64, color: 'primary.main', mb: 2 }} />
        <Typography variant="h6" gutterBottom>
          {isDragActive ? 'Drop your document here' : 'Upload Requirement Document'}
        </Typography>
        <Typography variant="body2" color="text.secondary" sx={{ mb: 2 }}>
          Drag and drop your BRD, SRS, or user story document here, or click to browse
        </Typography>
        <Box sx={{ display: 'flex', gap: 1, justifyContent: 'center', flexWrap: 'wrap' }}>
          <Chip label="PDF" size="small" />
          <Chip label="Word (.docx)" size="small" />
          <Chip label="Text (.txt)" size="small" />
          <Chip label="Markdown (.md)" size="small" />
          <Chip label="JSON" size="small" />
        </Box>
      </Paper>

      {uploading && (
        <Box sx={{ mt: 3, textAlign: 'center' }}>
          <CircularProgress />
          <Typography variant="body2" sx={{ mt: 2 }}>
            Analyzing document with AI...
          </Typography>
        </Box>
      )}

      {error && (
        <Alert severity="error" sx={{ mt: 2 }}>
          {error}
        </Alert>
      )}

      {success && uploadedFile && (
        <Alert
          severity="success"
          icon={<SuccessIcon />}
          sx={{ mt: 2 }}
        >
          <Typography variant="body2">
            <strong>{uploadedFile.name}</strong> uploaded and analyzed successfully!
          </Typography>
          <Typography variant="caption">
            Extracting requirements...
          </Typography>
        </Alert>
      )}

      <Box sx={{ mt: 4 }}>
        <Typography variant="h6" gutterBottom>
          Supported Document Types
        </Typography>
        <List>
          <ListItem>
            <FileIcon sx={{ mr: 2 }} />
            <ListItemText
              primary="Business Requirement Documents (BRD)"
              secondary="Detailed business requirements and specifications"
            />
          </ListItem>
          <ListItem>
            <FileIcon sx={{ mr: 2 }} />
            <ListItemText
              primary="Software Requirement Specifications (SRS)"
              secondary="Technical specifications and system requirements"
            />
          </ListItem>
          <ListItem>
            <FileIcon sx={{ mr: 2 }} />
            <ListItemText
              primary="User Stories & Acceptance Criteria"
              secondary="Agile user stories with acceptance criteria"
            />
          </ListItem>
          <ListItem>
            <FileIcon sx={{ mr: 2 }} />
            <ListItemText
              primary="API Specifications (OpenAPI/Swagger)"
              secondary="REST API documentation in JSON or YAML format"
            />
          </ListItem>
        </List>
      </Box>
    </Box>
  );
};

export default DocumentUpload;
