import { useEffect, useRef, useState } from 'react';

type Msg = { role: 'user' | 'assistant'; text: string };

const SYSTEM = `You are Velo AI, assistant for Velo C — verified gaming configs, APKs, AI editing tools, video resources and premium packs. Be warm, concrete, brief: max 60 words, plain text, no emoji. For downloads, name the hub (Gaming / Editing / Video / Premium) and tell them to tap that tile. If unsure, say so and point to Telegram @Thecrackedx.`;

const KB: Array<[RegExp, string]> = [
  [/bgmi|pubg|fps|gfx|sensitivity|free ?fire|codm|call of duty/i, 'Gaming Hub has GFX tools, FPS configs and sensitivity setups — open the "Gaming APKs & Mods" tile.'],
  [/capcut|remini|edit|photo|ai tool/i, 'Editing tools sit in the AI Editing Hub — CapCut, Remini and enhancement tools are listed there.'],
  [/sfx|sound|overlay|transition|b-?roll|video/i, 'SFX, overlays, transitions and B-roll are in the Video Hub.'],
  [/pack|bundle|premium/i, 'Premium Packs bundle multiple resources into one download — open the Premium Hub.'],
  [/broken|not work|404|link/i, 'Report the exact file name on Telegram @Thecrackedx and it gets fixed or pulled.'],
];
const CHIPS = ['Best GFX tool for BGMI', 'CapCut Pro available?', 'Video SFX pack', 'Link is broken'];
const offline = (q: string) => {
  for (const [re, a] of KB) if (re.test(q)) return a;
  return 'Gaming, Editing, Video ya Premium — kaunsa hub chahiye? Main usi tile par bhej deta hoon.';
};

export default function VeloAI() {
  const [open, setOpen] = useState(false);
  const [input, setInput] = useState('');
  const [busy, setBusy] = useState(false);
  const [msgs, setMsgs] = useState<Msg[]>([{ role: 'assistant', text: 'Velo AI here. Batao kya chahiye — config, tool ya resource?' }]);
  const listRef = useRef<HTMLDivElement>(null);
  const taRef = useRef<HTMLTextAreaElement>(null);

  useEffect(() => { if (open) taRef.current?.focus(); }, [open]);
  useEffect(() => { listRef.current?.scrollTo({ top: 99999, behavior: 'smooth' }); }, [msgs, busy]);
  useEffect(() => {
    const h = (e: KeyboardEvent) => { if (e.key === 'Escape') setOpen(false); };
    window.addEventListener('keydown', h);
    return () => window.removeEventListener('keydown', h);
  }, []);

  async function send(raw?: string) {
    const q = (raw ?? input).trim();
    if (!q || busy) return;
    const next = [...msgs, { role: 'user' as const, text: q }];
    setMsgs(next); setInput(''); setBusy(true);
    let reply = '';
    try {
      const res = await fetch('https://text.pollinations.ai/openai', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ model: 'openai', temperature: 0.6, messages: [
          { role: 'system', content: SYSTEM },
          ...next.slice(-6).map(m => ({ role: m.role, content: m.text })),
        ] }),
      });
      if (res.ok) { const d = await res.json(); reply = d?.choices?.[0]?.message?.content?.trim() ?? ''; }
      if (!reply) {
        const r2 = await fetch('https://text.pollinations.ai/' + encodeURIComponent(q + '\n\nAnswer in max 50 words about Velo C downloads.') + '?model=openai');
        if (r2.ok) reply = (await r2.text()).trim();
      }
    } catch { /* offline fallback */ }
    setMsgs(m => [...m, { role: 'assistant', text: reply || offline(q) }]);
    setBusy(false);
  }

  return (
    <>
      <style>{`
      .vcai-fab{position:fixed;right:16px;bottom:16px;z-index:60;width:54px;height:54px;border-radius:16px;background:var(--ink);color:#fff;display:flex;align-items:center;justify-content:center;border:0;cursor:pointer;transition:transform .2s ease}
      .vcai-fab:hover{transform:translateY(-2px)}
      .vcai-panel{position:fixed;z-index:61;right:12px;left:12px;bottom:78px;max-height:70vh;display:flex;flex-direction:column;background:var(--paper);border:1px solid var(--line);border-radius:16px;overflow:hidden;font-family:Inter,sans-serif}
      @media(min-width:640px){.vcai-panel{left:auto;width:352px;right:16px;max-height:540px}}
      .vcai-head{display:flex;align-items:center;justify-content:space-between;padding:12px 14px;border-bottom:1px solid var(--line)}
      .vcai-head strong{font-size:14px;color:var(--ink);display:block;letter-spacing:-.01em}
      .vcai-status{font-size:11px;color:var(--ink-3);text-transform:uppercase;letter-spacing:.14em}
      .vcai-x{background:none;border:0;color:var(--ink-3);font-size:22px;line-height:1;cursor:pointer}
      .vcai-list{flex:1;overflow-y:auto;padding:14px;display:flex;flex-direction:column;gap:9px}
      .vcai-msg{font-size:13.5px;line-height:1.5;padding:9px 12px;border-radius:12px;max-width:88%}
      .vcai-bot{background:var(--paper-2);border:1px solid var(--line);color:var(--ink);align-self:flex-start}
      .vcai-me{background:var(--ink);color:#fff;align-self:flex-end}
      .vcai-typing{display:flex;gap:4px}
      .vcai-typing i{width:5px;height:5px;border-radius:50%;background:var(--ink-3);animation:vcai-b 1s infinite}
      .vcai-typing i:nth-child(2){animation-delay:.15s}.vcai-typing i:nth-child(3){animation-delay:.3s}
      @keyframes vcai-b{0%,60%,100%{opacity:.3}30%{opacity:1}}
      .vcai-chips{display:flex;gap:6px;overflow-x:auto;padding:0 14px 10px}
      .vcai-chips button{white-space:nowrap;font-size:11.5px;padding:6px 10px;border:1px solid var(--line);border-radius:999px;background:#fff;color:var(--ink-2);cursor:pointer}
      .vcai-chips button:hover{border-color:var(--ink);color:var(--ink)}
      .vcai-form{display:flex;gap:8px;padding:10px 12px;border-top:1px solid var(--line);align-items:flex-end}
      .vcai-form textarea{flex:1;resize:none;border:1px solid var(--line);border-radius:11px;padding:9px 11px;font:inherit;font-size:13.5px;color:var(--ink);background:#fff;outline:none;max-height:96px}
      .vcai-form textarea:focus{border-color:var(--ink)}
      .vcai-form button{background:var(--ink);color:#fff;border:0;border-radius:11px;padding:9px 14px;font-size:12.5px;font-weight:700;cursor:pointer}
      .vcai-form button:disabled{opacity:.55}
      `}</style>
      <button type="button" className="vcai-fab" aria-label="Open Velo AI chat" aria-expanded={open} onClick={() => setOpen(o => !o)}>
        <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.8" strokeLinecap="round"><rect x="3" y="7" width="18" height="13" rx="4"/><path d="M12 3v4M8.5 13h.01M15.5 13h.01M9 17h6"/></svg>
      </button>
      {open && (
        <div className="vcai-panel" role="dialog" aria-label="Velo AI chat">
          <div className="vcai-head"><div><strong>Velo AI</strong><span className="vcai-status">Online</span></div>
            <button type="button" className="vcai-x" aria-label="Close chat" onClick={() => setOpen(false)}>&times;</button></div>
          <div className="vcai-list" ref={listRef} aria-live="polite">
            {msgs.map((m, i) => <div key={i} className={'vcai-msg ' + (m.role === 'user' ? 'vcai-me' : 'vcai-bot')}>{m.text}</div>)}
            {busy && <div className="vcai-msg vcai-bot vcai-typing"><i/><i/><i/></div>}
          </div>
          <div className="vcai-chips">{CHIPS.map(c => <button key={c} type="button" onClick={() => send(c)}>{c}</button>)}</div>
          <form className="vcai-form" onSubmit={e => { e.preventDefault(); send(); }}>
            <textarea ref={taRef} rows={1} value={input} aria-label="Message Velo AI" placeholder="Ask about a file or tool..."
              onChange={e => setInput(e.target.value)}
              onKeyDown={e => { if (e.key === 'Enter' && !e.shiftKey) { e.preventDefault(); send(); } }} />
            <button type="submit" disabled={busy}>Send</button>
          </form>
        </div>
      )}
    </>
  );
}
