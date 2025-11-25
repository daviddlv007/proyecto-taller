import type { RouteObject } from 'react-router-dom';
import LayoutUsuario from '../../components/LayoutUsuario';
import Home from '../ventas/HomeUsuario';
import Apps from '../aplicaciones/Apps';
import Purchases from '../ventas/Purchases';
import Favorites from '../aplicaciones/Favorites';
import Guide from '../soporte/GuideUsuario';
import PaymentSuccess from '../ventas/PaymentSuccess';
import PaymentCancel from '../ventas/PaymentCancel';
import HomeIcon from '@mui/icons-material/Home';
import AppsIcon from '@mui/icons-material/Apps';
import ShoppingBagIcon from '@mui/icons-material/ShoppingBag';
import FavoriteIcon from '@mui/icons-material/Favorite';
import MenuBookIcon from '@mui/icons-material/MenuBook';

export const usuarioRoutes: RouteObject[] = [
  {
    path: '/usuario',
    element: <LayoutUsuario />,
    children: [
      {
        path: 'home',
        element: <Home />,
        handle: { label: 'Inicio', icon: <HomeIcon />, sidebar: true },
      },
      {
        path: 'apps',
        element: <Apps />,
        handle: { label: 'Explorar Apps', icon: <AppsIcon />, sidebar: true },
      },
      {
        path: 'purchases',
        element: <Purchases />,
        handle: { label: 'Mis Compras & Reviews', icon: <ShoppingBagIcon />, sidebar: true },
      },
      {
        path: 'favorites',
        element: <Favorites />,
        handle: { label: 'Favoritos', icon: <FavoriteIcon />, sidebar: true },
      },
      {
        path: 'guide',
        element: <Guide />,
        handle: { label: 'Guía del Usuario', icon: <MenuBookIcon />, sidebar: true },
      },
      {
        path: 'payment-success',
        element: <PaymentSuccess />,
        handle: { sidebar: false },
      },
      {
        path: 'payment-cancel',
        element: <PaymentCancel />,
        handle: { sidebar: false },
      },
    ],
  },
];

export default usuarioRoutes;
