'use client';

import { useTranslations } from 'next-intl';
import { usePathname } from '@/i18n/navigation';
import { Link } from '@/i18n/navigation';
import {
  LayoutDashboard,
  Briefcase,
  ArrowRightLeft,
  Upload,
  BookOpen,
  Search,
  BarChart2,
  Settings,
} from 'lucide-react';
import type { ComponentType } from 'react';

type NavItem = {
  href: string;
  icon: ComponentType<{ size?: number; 'aria-hidden'?: boolean | 'true' | 'false' }>;
  labelKey:
    | 'dashboard'
    | 'portfolio'
    | 'transactions'
    | 'imports'
    | 'journal'
    | 'research'
    | 'analytics'
    | 'settings';
};

const navItems: NavItem[] = [
  { href: '/', icon: LayoutDashboard, labelKey: 'dashboard' },
  { href: '/portfolio', icon: Briefcase, labelKey: 'portfolio' },
  { href: '/transactions', icon: ArrowRightLeft, labelKey: 'transactions' },
  { href: '/imports', icon: Upload, labelKey: 'imports' },
  { href: '/journal', icon: BookOpen, labelKey: 'journal' },
  { href: '/research', icon: Search, labelKey: 'research' },
  { href: '/analytics', icon: BarChart2, labelKey: 'analytics' },
  { href: '/settings', icon: Settings, labelKey: 'settings' },
];

export function AppSidebar() {
  const t = useTranslations('navigation');
  const pathname = usePathname();

  return (
    <aside className="hidden lg:flex flex-col w-60 shrink-0 border-r border-slate-200 bg-white">
      <div className="flex h-16 items-center border-b border-slate-200 px-6">
        <span className="text-xl font-semibold tracking-tight text-slate-900">Luma</span>
      </div>
      <nav className="flex-1 overflow-y-auto px-3 py-4" aria-label="Main navigation">
        <ul className="space-y-0.5">
          {navItems.map(({ href, icon: Icon, labelKey }) => {
            const isActive =
              pathname === href || (href !== '/' && pathname.startsWith(href));
            return (
              <li key={href}>
                <Link
                  href={href}
                  aria-current={isActive ? 'page' : undefined}
                  className={`flex items-center gap-3 rounded-xl px-3 py-2.5 text-sm font-medium transition-colors ${
                    isActive
                      ? 'bg-slate-100 text-slate-900'
                      : 'text-slate-600 hover:bg-slate-50 hover:text-slate-900'
                  }`}
                >
                  <Icon size={18} aria-hidden />
                  <span>{t(labelKey)}</span>
                </Link>
              </li>
            );
          })}
        </ul>
      </nav>
    </aside>
  );
}
