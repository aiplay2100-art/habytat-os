import type { Metadata } from 'next';
import './globals.css';

export const metadata: Metadata = {
  title: 'Habytat OS — KPI/KRI Performance Platform',
  description: 'Track KRA/KPI performance, monitor risk, and manage leads in one platform.',
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body className="antialiased">{children}</body>
    </html>
  );
}
