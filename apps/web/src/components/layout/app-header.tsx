import { LanguageSwitcher } from './language-switcher';

export function AppHeader() {
  return (
    <header className="flex h-16 shrink-0 items-center justify-between border-b border-slate-200 bg-white px-6">
      <div className="lg:hidden">
        <span className="text-xl font-semibold tracking-tight text-slate-900">Luma</span>
      </div>
      <div className="flex-1" />
      <LanguageSwitcher />
    </header>
  );
}
