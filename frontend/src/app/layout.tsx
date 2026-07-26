import './globals.css';
import type { Metadata } from 'next';

export const metadata: Metadata = {
  title: 'Business Success & Failure Rate Calculator | AI Startup Risk Engine',
  description: 'Privacy-first open-source business success probability, actuarial survival curves, and Monte Carlo financial stress-testing calculator.',
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="en" className="dark">
      <body className="bg-slate-950 text-slate-100 antialiased selection:bg-cyan-500 selection:text-white">
        {children}
      </body>
    </html>
  );
}
