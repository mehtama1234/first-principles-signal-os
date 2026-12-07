import React, { useState } from 'react';
import { BoundaryNote, Button } from '@mehtama1234/signal-desk-ui';
import { MarkdownNote } from '@mehtama1234/signal-desk-ui/editor';
import { LibraryPillar } from '../api';

export function LibraryView({
  pillars,
  driveFolderUrl,
  selectedSlug,
  onSelectSlug,
  onJumpToLab,
}: {
  pillars: LibraryPillar[];
  driveFolderUrl: string;
  selectedSlug: string;
  onSelectSlug: (slug: string) => void;
  onJumpToLab: (limit: string) => void;
}) {
  const [copied, setCopied] = useState(false);
  const current = pillars.find((p) => p.slug === selectedSlug) || pillars[0] || null;

  const copyPrompt = () => {
    if (!current?.podcast_prompt) return;
    navigator.clipboard?.writeText(current.podcast_prompt);
    setCopied(true);
    setTimeout(() => setCopied(false), 1800);
  };

  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: '1.1rem' }}>
      <div className="sos-card sos-card-subtle" style={{ display: 'flex', justifyContent: 'space-between', flexWrap: 'wrap', gap: '0.75rem', alignItems: 'center' }}>
        <div>
          <h2 style={{ margin: 0 }}>The Observatory &amp; Editorial Reading Room</h2>
          <p className="sos-muted" style={{ margin: '0.2rem 0 0', fontSize: '0.86rem' }}>
            All 8 macro thematic pillars covering 208 transcripts, rendered with <code>@mehtama1234/signal-desk-ui/editor</code>&apos;s safe kit-native <code>MarkdownNote</code>, Zero-GPU lab proofs, and NotebookLM podcast prompts.
          </p>
        </div>
        {driveFolderUrl && (
          <a href={driveFolderUrl} target="_blank" rel="noreferrer" className="sos-nav-btn" style={{ textDecoration: 'none' }}>
            Open Synced NotebookLM Drive (24 files) ↗
          </a>
        )}
      </div>

      <div className="sos-split">
        <div className="sos-card sos-scroll">
          <div className="sos-mono sos-muted">8 Core Thematic Pillars (Wave 1 + Wave 2)</div>
          {pillars.map((p, idx) => (
            <button
              key={p.slug}
              onClick={() => onSelectSlug(p.slug)}
              className="sos-card"
              style={{
                textAlign: 'left',
                cursor: 'pointer',
                padding: '0.7rem 0.85rem',
                borderColor: current?.slug === p.slug ? 'var(--sos-accent)' : undefined,
              }}
            >
              <div style={{ display: 'flex', justifyContent: 'space-between', gap: '0.4rem' }}>
                <span className="sos-pill sos-pill-accent">#{idx + 1} · {p.fundamental_limit}</span>
                {p.lab?.passed && <span className="sos-pill sos-pill-verified">Zero-GPU PASS</span>}
              </div>
              <div style={{ fontWeight: 600, fontSize: '0.88rem', marginTop: '0.35rem' }}>{p.title}</div>
              <div className="sos-mono sos-muted" style={{ marginTop: '0.2rem' }}>{p.slug}</div>
            </button>
          ))}
        </div>

        <div style={{ display: 'flex', flexDirection: 'column', gap: '1rem' }}>
          {current && (
            <>
              <div className="sos-card">
                <div style={{ display: 'flex', flexWrap: 'wrap', gap: '0.4rem', marginBottom: '0.5rem' }}>
                  <span className="sos-pill sos-pill-accent">{current.fundamental_limit}</span>
                  <span className="sos-pill sos-pill-draft">
                    {current.claims_allowed ? 'Verified Claim' : 'Draft · Awaiting Meaning Review'}
                  </span>
                  {current.everyday_words.map((w) => (
                    <span key={w} className="sos-pill">{w}</span>
                  ))}
                </div>
                <h2 style={{ margin: '0 0 0.4rem' }}>{current.title}</h2>
                <p style={{ margin: '0 0 0.5rem', fontSize: '0.92rem' }}>{current.layer_1_plain_answer}</p>
                {current.familiar_situation?.what_analogy_does_not_preserve && (
                  <BoundaryNote>
                    <strong>Where the analogy breaks:</strong> {current.familiar_situation.what_analogy_does_not_preserve}
                  </BoundaryNote>
                )}
              </div>

              {current.lab && (
                <div className="sos-card sos-card-subtle">
                  <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', flexWrap: 'wrap', gap: '0.5rem' }}>
                    <span className="sos-pill sos-pill-verified">Zero-GPU Pure-Python Proof · {current.lab.lab_id}</span>
                    <Button onClick={() => onJumpToLab(current.fundamental_limit)}>Explore Disproof Lab →</Button>
                  </div>
                  <p style={{ margin: '0.5rem 0', fontSize: '0.88rem' }}>{current.lab.takeaway}</p>
                  <div style={{ display: 'flex', flexWrap: 'wrap', gap: '0.45rem' }}>
                    {Object.entries(current.lab.metrics).map(([k, v]) => (
                      <span key={k} className="sos-pill">{k}: <strong>{String(v)}</strong></span>
                    ))}
                  </div>
                </div>
              )}

              {current.podcast_prompt && (
                <div className="sos-card">
                  <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', gap: '0.5rem', marginBottom: '0.4rem' }}>
                    <strong>NotebookLM Podcast Host Prompt</strong>
                    <Button onClick={copyPrompt}>{copied ? 'Copied!' : 'Copy Host Prompt'}</Button>
                  </div>
                  <div className="sos-mono sos-muted" style={{ lineHeight: 1.5 }}>{current.podcast_prompt}</div>
                </div>
              )}

              <div className="sos-card">
                <MarkdownNote source={current.survey_markdown} mode="reader" topLevel={2} label={current.title} />
              </div>
            </>
          )}
        </div>
      </div>
    </div>
  );
}
