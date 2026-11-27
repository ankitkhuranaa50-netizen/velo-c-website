import { createRoot } from 'react-dom/client';
import VeloAI from './VeloAI';
const el = document.createElement('div');
el.id = 'velo-ai-root';
document.body.appendChild(el);
createRoot(el).render(<VeloAI />);
