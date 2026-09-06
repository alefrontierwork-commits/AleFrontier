import type { Metadata } from 'next';
import './globals.css';

export const metadata: Metadata = {
  title: '지원서 진단',
  description: '공고와 경험을 입력해 지원서 보완 포인트를 확인하는 프로토타입',
};

export default function RootLayout({ children }: Readonly<{ children: React.ReactNode }>) {
  return <html lang="ko"><body>{children}</body></html>;
}
