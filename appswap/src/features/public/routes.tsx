import type { RouteObject } from 'react-router-dom';
import LayoutPublic from '../../components/LayoutPublic';
import LandingHome from '../soporte/LandingHome';
import ForBuyers from '../soporte/ForBuyers';
import ForVendors from '../soporte/ForVendors';
import Contact from '../soporte/Contact';
import BuyerGuide from '../soporte/BuyerGuide';

export const publicRoutes: RouteObject[] = [
  {
    path: '/',
    element: <LayoutPublic />,
    children: [
      {
        index: true,
        element: <LandingHome />,
      },
      {
        path: 'for-buyers',
        element: <ForBuyers />,
      },
      {
        path: 'for-vendors',
        element: <ForVendors />,
      },
      {
        path: 'contact',
        element: <Contact />,
      },
      {
        path: 'buyer-guide',
        element: <BuyerGuide />,
      },
    ],
  },
];

export default publicRoutes;
