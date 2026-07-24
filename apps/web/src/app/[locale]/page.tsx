import { useTranslations } from 'next-intl';
import { setRequestLocale } from 'next-intl/server';
import { use } from 'react';

type Props = {
  params: Promise<{ locale: string }>;
};

export default function DashboardPage({ params }: Props) {
  const { locale } = use(params);
  setRequestLocale(locale);

  const t = useTranslations('dashboard');

  return (
    <div className="max-w-4xl">
      <h1 className="text-2xl font-semibold text-slate-900">{t('yourPortfolios')}</h1>
      <p className="mt-1 text-slate-500">{t('welcome')}</p>
    </div>
  );
}
