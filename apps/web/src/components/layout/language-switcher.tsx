'use client';

import { useLocale, useTranslations } from 'next-intl';
import { usePathname, useRouter } from '@/i18n/navigation';
import { useTransition } from 'react';

export function LanguageSwitcher() {
  const locale = useLocale();
  const pathname = usePathname();
  const router = useRouter();
  const t = useTranslations('common');
  const [isPending, startTransition] = useTransition();

  function handleLocaleChange(newLocale: string) {
    startTransition(() => {
      router.replace(pathname, { locale: newLocale });
    });
  }

  return (
    <div className="flex items-center gap-1 text-sm" role="group" aria-label="Language">
      <button
        type="button"
        onClick={() => handleLocaleChange('en')}
        disabled={locale === 'en' || isPending}
        aria-pressed={locale === 'en'}
        className={`rounded-md px-2 py-1 transition-colors ${
          locale === 'en'
            ? 'font-medium text-slate-900 cursor-default'
            : 'text-slate-500 hover:text-slate-700'
        }`}
      >
        {t('english')}
      </button>
      <span className="select-none text-slate-300" aria-hidden="true">
        |
      </span>
      <button
        type="button"
        onClick={() => handleLocaleChange('zh-CN')}
        disabled={locale === 'zh-CN' || isPending}
        aria-pressed={locale === 'zh-CN'}
        className={`rounded-md px-2 py-1 transition-colors ${
          locale === 'zh-CN'
            ? 'font-medium text-slate-900 cursor-default'
            : 'text-slate-500 hover:text-slate-700'
        }`}
      >
        {t('simplifiedChinese')}
      </button>
    </div>
  );
}
