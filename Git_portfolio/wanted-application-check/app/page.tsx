import EvidenceFit from './evidencefit';

export default function Home() {
  return <EvidenceFit aiEnabled={process.env.EVIDENCEFIT_AI_ENABLED === 'true'} />;
}
