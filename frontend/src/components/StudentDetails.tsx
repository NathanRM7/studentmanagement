import { useEffect, useState } from 'react';
import { useNavigate } from 'react-router-dom';
import {
  Container,
  Box,
  Paper,
  Typography,
  Button,
  Card,
  CardContent,
} from '@mui/material';
import LogoutIcon from '@mui/icons-material/Logout';

interface StudentData {
  id: number;
  firstname: string;
  lastname: string;
  regno: string;
  dateofbirth: string;
  degree: string;
  year: string;
  hall_no: string;
  seat_no: string;
}

function StudentDetails() {
  const navigate = useNavigate();
  const [studentData, setStudentData] = useState<StudentData | null>(null);

  useEffect(() => {
    const data = localStorage.getItem('studentData');
    if (data) {
      setStudentData(JSON.parse(data));
    } else {
      navigate('/student');
    }
  }, [navigate]);

  const handleLogout = () => {
    localStorage.removeItem('studentData');
    navigate('/student');
  };

  if (!studentData) return null;

  return (
    <Container maxWidth="md">
      <Box sx={{ mt: 4 }}>
        <Box sx={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', mb: 3 }}>
          <Typography variant="h4" component="h1">
            Student Details
          </Typography>
          <Button
            variant="outlined"
            startIcon={<LogoutIcon />}
            onClick={handleLogout}
          >
            Logout
          </Button>
        </Box>

        <Paper elevation={3} sx={{ p: 4 }}>
          <Box sx={{ display: 'flex', flexDirection: 'column', gap: 3 }}>
            <Card>
              <CardContent>
                <Typography variant="h5" gutterBottom>
                  {studentData.firstname} {studentData.lastname}
                </Typography>
                <Typography color="text.secondary" gutterBottom>
                  Registration Number: {studentData.regno}
                </Typography>
              </CardContent>
            </Card>

            <Box sx={{ display: 'grid', gridTemplateColumns: { xs: '1fr', sm: '1fr 1fr' }, gap: 3 }}>
              <Card>
                <CardContent>
                  <Typography color="text.secondary" gutterBottom>
                    Date of Birth
                  </Typography>
                  <Typography variant="h6">
                    {studentData.dateofbirth}
                  </Typography>
                </CardContent>
              </Card>

              <Card>
                <CardContent>
                  <Typography color="text.secondary" gutterBottom>
                    Degree
                  </Typography>
                  <Typography variant="h6">
                    {studentData.degree}
                  </Typography>
                </CardContent>
              </Card>

              <Card>
                <CardContent>
                  <Typography color="text.secondary" gutterBottom>
                    Year
                  </Typography>
                  <Typography variant="h6">
                    {studentData.year}
                  </Typography>
                </CardContent>
              </Card>

              <Card>
                <CardContent>
                  <Typography color="text.secondary" gutterBottom>
                    Hall Number
                  </Typography>
                  <Typography variant="h6">
                    {studentData.hall_no}
                  </Typography>
                </CardContent>
              </Card>
            </Box>

            <Card>
              <CardContent>
                <Typography color="text.secondary" gutterBottom>
                  Seat Number
                </Typography>
                <Typography variant="h6">
                  {studentData.seat_no}
                </Typography>
              </CardContent>
            </Card>
          </Box>
        </Paper>
      </Box>
    </Container>
  );
}

export default StudentDetails;
