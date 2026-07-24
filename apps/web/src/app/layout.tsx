import type { ReactNode } from 'react';

// The [locale] layout provides <html> and <body>.
// This root layout is required by Next.js App Router
// but delegates rendering to the locale segment.
export default function RootLayout({ children }: { children: ReactNode }) {
  return children;
}
