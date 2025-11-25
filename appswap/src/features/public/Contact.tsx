import React, { useState } from 'react';
import { Typography, Button, Box, Card, CardContent, Container, TextField, CircularProgress } from '@mui/material';
import SendIcon from '@mui/icons-material/Send';
import { toast } from 'react-toastify';
import { API_BASE_URL } from '../../config/api';

const Contact: React.FC = () => {
  const [formData, setFormData] = useState({
    nombre: '',
    correo: '',
    asunto: '',
    mensaje: '',
  });
  const [isSubmitting, setIsSubmitting] = useState(false);

  const handleChange = (e: React.ChangeEvent<HTMLInputElement | HTMLTextAreaElement>) => {
    setFormData({
      ...formData,
      [e.target.name]: e.target.value,
    });
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();

    // Validación básica
    if (!formData.nombre || !formData.correo || !formData.asunto || !formData.mensaje) {
      toast.error('Por favor completa todos los campos');
      return;
    }

    setIsSubmitting(true);

    try {
      const response = await fetch(`${API_BASE_URL}/public/contacto`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify(formData),
      });

      if (!response.ok) {
        throw new Error('Error al enviar el mensaje');
      }

      toast.success('Mensaje enviado correctamente. Te contactaremos pronto.');

      // Limpiar formulario
      setFormData({
        nombre: '',
        correo: '',
        asunto: '',
        mensaje: '',
      });
    } catch (error) {
      toast.error('Error al enviar el mensaje. Por favor intenta de nuevo.');
      console.error('Error:', error);
    } finally {
      setIsSubmitting(false);
    }
  };

  return (
    <Container maxWidth="md" sx={{ py: 6 }}>
      <Box sx={{ textAlign: 'center', mb: 4 }}>
        <Typography variant="h3" component="h1" gutterBottom fontWeight={700}>
          Contacto
        </Typography>
        <Typography variant="h6" color="text.secondary" paragraph>
          ¿Tienes preguntas? Estamos aquí para ayudarte
        </Typography>
      </Box>

      <Card elevation={2}>
        <CardContent sx={{ p: 4 }}>
          <form onSubmit={handleSubmit}>
            <Box sx={{ display: 'flex', flexDirection: 'column', gap: 3 }}>
              <TextField
                fullWidth
                label="Nombre"
                name="nombre"
                value={formData.nombre}
                onChange={handleChange}
                required
              />

              <TextField
                fullWidth
                label="Correo Electrónico"
                name="correo"
                type="email"
                value={formData.correo}
                onChange={handleChange}
                required
              />

              <TextField
                fullWidth
                label="Asunto"
                name="asunto"
                value={formData.asunto}
                onChange={handleChange}
                required
              />

              <TextField
                fullWidth
                label="Mensaje"
                name="mensaje"
                multiline
                rows={6}
                value={formData.mensaje}
                onChange={handleChange}
                required
              />

              <Button
                type="submit"
                variant="contained"
                size="large"
                startIcon={isSubmitting ? <CircularProgress size={20} color="inherit" /> : <SendIcon />}
                disabled={isSubmitting}
                sx={{ alignSelf: 'flex-start' }}
              >
                {isSubmitting ? 'Enviando...' : 'Enviar Mensaje'}
              </Button>
            </Box>
          </form>
        </CardContent>
      </Card>

      <Box sx={{ mt: 4, textAlign: 'center' }}>
        <Typography variant="body2" color="text.secondary" paragraph>
          También puedes contactarnos directamente en:
        </Typography>
        <Typography variant="body1" fontWeight={600}>
          contacto@appswap.com
        </Typography>
      </Box>
    </Container>
  );
};

export default Contact;
