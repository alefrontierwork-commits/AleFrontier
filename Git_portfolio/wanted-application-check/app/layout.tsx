import type { Metadata } from 'next';
import './globals.css';

export const metadata: Metadata = {
  title: '에비던스핏 | EvidenceFit',
  description: '채용공고의 요구사항과 실제 경험 원문을 연결하는 근거 검토 도구',
};

export default function RootLayout({ children }: Readonly<{ children: React.ReactNode }>) {
  return <html lang="ko"><body>{children}</body></html>;
}
