import React from 'react';
import { createRoot } from 'react-dom/client';
import { AppShell } from '@crm-platform/design-system';
import '@crm-platform/design-system/styles.css';
import './styles.css';

createRoot(document.getElementById('root')!).render(
  <React.StrictMode>
    <AppShell name="dashboard" />
  </React.StrictMode>,
);
