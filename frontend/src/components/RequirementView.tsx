import React from 'react';
import { Box, Typography, List, ListItem, ListItemText, Button, Chip, Paper } from '@mui/material';

interface RequirementViewProps {
  requirements: any[];
  onNext: () => void;
  onBack: () => void;
}

const RequirementView: React.FC<RequirementViewProps> = ({ requirements, onNext, onBack }) => {
  return (
    <Box>
      <Typography variant="h5" gutterBottom>
        Extracted Requirements
      </Typography>
      <Typography variant="body2" color="text.secondary" sx={{ mb: 3 }}>
        Review the requirements identified by AI. You can proceed to generate test cases.
      </Typography>

      {requirements.map((req, index) => (
        <Paper key={index} sx={{ p: 2, mb: 2 }}>
          <Box sx={{ display: 'flex', alignItems: 'center', gap: 1, mb: 1 }}>
            <Chip label={req.requirement_id} color="primary" size="small" />
            <Chip label={req.priority} color="secondary" size="small" />
          </Box>
          <Typography variant="h6">{req.title}</Typography>
          <Typography variant="body2" color="text.secondary" sx={{ mt: 1 }}>
            {req.description}
          </Typography>
          <Typography variant="caption" sx={{ mt: 1, display: 'block' }}>
            Feature: {req.feature}
          </Typography>
        </Paper>
      ))}

      <Box sx={{ display: 'flex', gap: 2, mt: 3 }}>
        <Button onClick={onBack}>Back</Button>
        <Button variant="contained" onClick={onNext}>
          Generate Test Cases
        </Button>
      </Box>
    </Box>
  );
};

export default RequirementView;
