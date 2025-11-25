import { useState } from 'react';
import { useQuery, useMutation } from '@tanstack/react-query';
import { API_BASE_URL } from '../config/api';
import {
  IconButton,
  Badge,
  Menu,
  MenuItem,
  Typography,
  Box,
  Divider,
  Button,
  ListItemText,
  Chip,
} from '@mui/material';
import NotificationsIcon from '@mui/icons-material/Notifications';
import NotificationsNoneIcon from '@mui/icons-material/NotificationsNone';
import CheckIcon from '@mui/icons-material/Check';

interface Notificacion {
  id: number;
  titulo: string;
  mensaje: string;
  tipo: string;
  leido: boolean;
  fecha: string;
}

interface NotificationsProps {
  userRole: 'usuario' | 'desarrollador';
}

export default function Notifications({ userRole }: NotificationsProps) {
  const [anchorEl, setAnchorEl] = useState<null | HTMLElement>(null);
  const open = Boolean(anchorEl);

  const baseUrl = userRole === 'usuario' ? '/usuario' : '/desarrollador';

  // Query para obtener notificaciones
  const { data: notificationsData, refetch } = useQuery({
    queryKey: ['notificaciones', userRole],
    queryFn: async () => {
      const token = localStorage.getItem('token');
      const response = await fetch(`${API_BASE_URL}${baseUrl}/notificaciones`, {
        headers: {
          'Authorization': `Bearer ${token}`
        }
      });
      if (!response.ok) throw new Error('Error al obtener notificaciones');
      return response.json();
    },
    refetchInterval: 30000, // Refetch cada 30 segundos
  });

  // Query para contar no leídas
  const { data: countData } = useQuery({
    queryKey: ['notificaciones-count', userRole],
    queryFn: async () => {
      const token = localStorage.getItem('token');
      const response = await fetch(`${API_BASE_URL}${baseUrl}/notificaciones/no-leidas/count`, {
        headers: {
          'Authorization': `Bearer ${token}`
        }
      });
      if (!response.ok) return { count: 0 };
      return response.json();
    },
    refetchInterval: 30000,
  });

  // Mutación para marcar como leída
  const marcarLeidaMutation = useMutation({
    mutationFn: async (notifId: number) => {
      const token = localStorage.getItem('token');
      const response = await fetch(`${API_BASE_URL}${baseUrl}/notificaciones/${notifId}/leer`, {
        method: 'PUT',
        headers: {
          'Authorization': `Bearer ${token}`
        }
      });
      if (!response.ok) throw new Error('Error al marcar notificación');
      return response.json();
    },
    onSuccess: () => {
      refetch();
    },
  });

  // Mutación para marcar todas como leídas
  const marcarTodasLeidasMutation = useMutation({
    mutationFn: async () => {
      const token = localStorage.getItem('token');
      const response = await fetch(`${API_BASE_URL}${baseUrl}/notificaciones/leer-todas`, {
        method: 'PUT',
        headers: {
          'Authorization': `Bearer ${token}`
        }
      });
      if (!response.ok) throw new Error('Error al marcar notificaciones');
      return response.json();
    },
    onSuccess: () => {
      refetch();
    },
  });

  const handleClick = (event: React.MouseEvent<HTMLElement>) => {
    setAnchorEl(event.currentTarget);
  };

  const handleClose = () => {
    setAnchorEl(null);
  };

  const handleMarcarLeida = (notifId: number) => {
    marcarLeidaMutation.mutate(notifId);
  };

  const handleMarcarTodasLeidas = () => {
    marcarTodasLeidasMutation.mutate();
  };

  const notificaciones: Notificacion[] = notificationsData?.notificaciones || [];
  const unreadCount = countData?.count || 0;

  const getTipoColor = (tipo: string) => {
    switch (tipo) {
      case 'venta':
        return 'success';
      case 'sistema':
        return 'info';
      case 'recomendacion':
        return 'warning';
      default:
        return 'default';
    }
  };

  return (
    <>
      <IconButton color="inherit" onClick={handleClick}>
        <Badge badgeContent={unreadCount} color="error">
          {unreadCount > 0 ? <NotificationsIcon /> : <NotificationsNoneIcon />}
        </Badge>
      </IconButton>

      <Menu
        anchorEl={anchorEl}
        open={open}
        onClose={handleClose}
        PaperProps={{
          sx: {
            width: 360,
            maxHeight: 500,
          },
        }}
      >
        <Box px={2} py={1} display="flex" justifyContent="space-between" alignItems="center">
          <Typography variant="h6">Notificaciones</Typography>
          {unreadCount > 0 && (
            <Button size="small" onClick={handleMarcarTodasLeidas}>
              Marcar todas como leídas
            </Button>
          )}
        </Box>
        <Divider />

        {notificaciones.length === 0 ? (
          <Box p={3} textAlign="center">
            <Typography variant="body2" color="text.secondary">
              No tienes notificaciones
            </Typography>
          </Box>
        ) : (
          notificaciones.map((notif) => (
            <MenuItem
              key={notif.id}
              onClick={() => !notif.leido && handleMarcarLeida(notif.id)}
              sx={{
                bgcolor: notif.leido ? 'transparent' : 'action.hover',
                flexDirection: 'column',
                alignItems: 'flex-start',
                py: 1.5,
              }}
            >
              <Box display="flex" justifyContent="space-between" width="100%" mb={0.5}>
                <Typography variant="subtitle2" fontWeight="bold">
                  {notif.titulo}
                </Typography>
                {!notif.leido && (
                  <IconButton size="small" onClick={(e) => {
                    e.stopPropagation();
                    handleMarcarLeida(notif.id);
                  }}>
                    <CheckIcon fontSize="small" />
                  </IconButton>
                )}
              </Box>
              <Typography variant="body2" color="text.secondary" mb={0.5}>
                {notif.mensaje}
              </Typography>
              <Box display="flex" gap={1} alignItems="center">
                <Chip label={notif.tipo} size="small" color={getTipoColor(notif.tipo)} />
                <Typography variant="caption" color="text.secondary">
                  {new Date(notif.fecha).toLocaleDateString()}
                </Typography>
              </Box>
            </MenuItem>
          ))
        )}
      </Menu>
    </>
  );
}
