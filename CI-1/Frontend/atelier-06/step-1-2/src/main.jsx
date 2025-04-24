import { StrictMode } from 'react';
import { createRoot } from 'react-dom/client';
import './index.css';
import App from './containers/App';
import AppStep1 from './containers/Step1';

createRoot(document.getElementById('root')).render(
  <StrictMode>
    <App />
    {/* <AppStep1 /> */}
  </StrictMode>
);
