import React, { useEffect, useState } from 'react';
import { Box, Button, TextField, Typography, Stack } from '@mui/material';
import { api } from '../../../services/api';
import { useNavigate, useParams } from 'react-router-dom';
import type { App } from '../../../types/types';

interface AppFormState {
  nombre: string;
  descripcion: string;
  categoria: string;
  url_aplicacion: string;
  imagen_portada?: string;
  precio: number;
  url_video?: string;
  plantilla_credenciales?: string;
}

export const AppForm = () => {
  const navigate = useNavigate();
  const { id } = useParams<{ id: string }>();
  const [form, setForm] = useState<AppFormState>({
    nombre: '',
    descripcion: '',
    categoria: '',
    url_aplicacion: '',
    imagen_portada: '',
    precio: 0,
    url_video: '',
    plantilla_credenciales: '',
  });
  const [loading, setLoading] = useState(false);

  // Cargar datos si es edición
  useEffect(() => {
    if (id) {
      (async () => {
        try {
          const apps = await api.getApps();
          const app = apps.find((a) => a.id === Number(id));
          if (app) {
            setForm({
              nombre: app.nombre,
              descripcion: app.descripcion,
              categoria: app.categoria,
              url_aplicacion: app.url_aplicacion,
              imagen_portada: app.imagen_portada ?? '',
              precio: app.precio ?? 0,
              url_video: app.url_video ?? '',
              plantilla_credenciales: '',
            });
          } else {
            alert('App no encontrada');
          }
        } catch (err) {
          console.error(err);
          alert('Error al cargar la app');
        }
      })();
    }
  }, [id]);

  const handleChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    setForm((prev) => ({ ...prev, [e.target.name]: e.target.value }));
  };

  const handleSubmit = async () => {
    setLoading(true);
    try {
      if (id) await api.updateApp(Number(id), form);
      else await api.createApp(form);
      navigate('/desarrollador/apps');
    } catch (err) {
      console.error(err);
      alert('Error al guardar la app');
    } finally {
      setLoading(false);
    }
  };

  return (
    <Box maxWidth={400} mx="auto" mt={4}>
      <Typography variant="h5" mb={2}>
        {id ? 'Editar App' : 'Nueva App'}
      </Typography>

      <TextField
        fullWidth
        label="Nombre"
        name="nombre"
        value={form.nombre}
        onChange={handleChange}
        margin="normal"
      />

      <TextField
        fullWidth
        label="Descripción"
        name="descripcion"
        value={form.descripcion}
        onChange={handleChange}
        margin="normal"
      />

      <TextField
        fullWidth
        label="Categoría"
        name="categoria"
        value={form.categoria}
        onChange={handleChange}
        margin="normal"
      />

      <TextField
        fullWidth
        label="URL de la app"
        name="url_aplicacion"
        value={form.url_aplicacion}
        onChange={handleChange}
        margin="normal"
      />

      <TextField
        fullWidth
        label="URL de la imagen de portada"
        name="imagen_portada"
        value={form.imagen_portada}
        onChange={handleChange}
        margin="normal"
        helperText="Opcional: una imagen para mostrar en la lista de apps"
      />

      <TextField
        fullWidth
        label="Precio (USD)"
        name="precio"
        type="number"
        value={form.precio}
        onChange={handleChange}
        margin="normal"
        helperText="Ingresa 0 para apps gratuitas"
        inputProps={{ min: 0, step: 0.01 }}
      />

      <TextField
        fullWidth
        label="URL de Video (opcional)"
        name="url_video"
        value={form.url_video}
        onChange={handleChange}
        margin="normal"
        helperText="Opcional: URL de un video demo de tu app"
      />

      <TextField
        fullWidth
        label="Plantilla de Credenciales (opcional)"
        name="plantilla_credenciales"
        value={form.plantilla_credenciales}
        onChange={handleChange}
        margin="normal"
        multiline
        rows={3}
        helperText="Opcional: JSON template para credenciales personalizadas"
      />

      <Stack direction="row" spacing={2} mt={2}>
        <Button variant="contained" onClick={handleSubmit} disabled={loading}>
          {id ? 'Actualizar' : 'Crear'}
        </Button>
        <Button variant="outlined" color="secondary" onClick={() => navigate(-1)}>
          Cancelar
        </Button>
      </Stack>
    </Box>
  );
};
