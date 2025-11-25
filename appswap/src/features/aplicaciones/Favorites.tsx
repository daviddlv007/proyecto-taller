import { useQuery } from '@tanstack/react-query';
import { API_BASE_URL } from '../../config/api';
import {
  Box,
  Typography,
  Grid,
  CircularProgress,
  Alert,
} from '@mui/material';
import FavoriteIcon from '@mui/icons-material/Favorite';
import type { App } from '../../types/types';
import { BuyerAppCard } from './BuyerAppCard';

export default function Favorites() {
  const {
    data: favoritosData,
    isLoading,
    error,
    refetch,
  } = useQuery({
    queryKey: ['favoritos'],
    queryFn: async () => {
      const token = localStorage.getItem('token');
      const response = await fetch(`${API_BASE_URL}/usuario/favoritos`, {
        headers: {
          'Authorization': `Bearer ${token}`
        }
      });
      if (!response.ok) throw new Error('Error al obtener favoritos');
      return response.json();
    },
  });

  if (isLoading) {
    return (
      <Box display="flex" justifyContent="center" alignItems="center" minHeight="400px">
        <CircularProgress />
      </Box>
    );
  }

  if (error) {
    return (
      <Alert severity="error">
        Error al cargar los favoritos. Por favor, intenta de nuevo.
      </Alert>
    );
  }

  const favoritos: App[] = favoritosData?.aplicaciones || [];

  return (
    <Box>
      <Box display="flex" alignItems="center" gap={2} mb={4}>
        <FavoriteIcon sx={{ fontSize: 40, color: 'error.main' }} />
        <Typography variant="h4" fontWeight="bold">
          Mis Favoritos
        </Typography>
      </Box>

      {favoritos.length === 0 ? (
        <Alert severity="info">
          No tienes aplicaciones favoritas aún. Explora nuestro catálogo y marca tus apps favoritas.
        </Alert>
      ) : (
        <Grid container spacing={3}>
          {favoritos.map((app) => (
            <Grid item xs={12} sm={6} md={4} key={app.id}>
              <BuyerAppCard app={app} onFavoritoChange={() => refetch()} />
            </Grid>
          ))}
        </Grid>
      )}
    </Box>
  );
}
