import type { ReactNode } from 'react';
import './styles.css';
export const metadata = {
  title: 'CRM Platform',
  description: 'Global business platform engineering preview',
};
export default function RootLayout({ children }: Readonly<{ children: ReactNode }>) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}
