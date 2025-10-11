import { Container, Box, Typography, Button, Paper } from '@mui/material';
import { useNavigate } from 'react-router-dom';
import AdminPanelSettingsIcon from '@mui/icons-material/AdminPanelSettings';
import SchoolIcon from '@mui/icons-material/School';

function Home() {
  const navigate = useNavigate();

  return (
    <Container maxWidth="md">
      <Box sx={{ mt: 8, display: 'flex', flexDirection: 'column', alignItems: 'center' }}>
        <Typography variant="h3" component="h1" gutterBottom>
          Student Management System
        </Typography>
        <Typography variant="h6" color="text.secondary" sx={{ mb: 4 }}>
          Select your login type
        </Typography>
        
        <Box sx={{ display: 'flex', gap: 3, mt: 4 }}>
          <Paper elevation={3} sx={{ p: 4, textAlign: 'center', minWidth: 250 }}>
            <AdminPanelSettingsIcon sx={{ fontSize: 60, color: 'primary.main', mb: 2 }} />
            <Typography variant="h5" gutterBottom>
              Admin Login
            </Typography>
            <Typography variant="body2" color="text.secondary" sx={{ mb: 2 }}>
              Manage users, view all records
            </Typography>
            <Button 
              variant="contained" 
              fullWidth
              onClick={() => navigate('/admin')}
            >
              Login as Admin
            </Button>
          </Paper>

          <Paper elevation={3} sx={{ p: 4, textAlign: 'center', minWidth: 250 }}>
            <SchoolIcon sx={{ fontSize: 60, color: 'secondary.main', mb: 2 }} />
            <Typography variant="h5" gutterBottom>
              Student Login
            </Typography>
            <Typography variant="body2" color="text.secondary" sx={{ mb: 2 }}>
              View your details
            </Typography>
            <Button 
              variant="contained" 
              color="secondary"
              fullWidth
              onClick={() => navigate('/student')}
            >
              Login as Student
            </Button>
          </Paper>
        </Box>
      </Box>
    </Container>
  );
}

export default Home;
