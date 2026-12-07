export interface DisproofMetric {
  label: string;
  baseline: string | number;
  method: string | number;
  unit: string;
  improvement: string;
}

export interface DisproofReceipt {
  experiment_id: string;
  title: string;
  status: string;
  script: string;
  script_sha256: string;
  plain_verdict: string;
  metrics: DisproofMetric[];
}

export interface SignalAtom {
  id: string;
  repo: string;
  path: string;
  kind: string;
  title: string;
  arena: 'course' | 'academia' | 'industrial_lab' | 'industry';
  org: string;
  date: string;
  theme: string;
  subtheme: string;
  subtheme_key: string;
  fundamental_limit: string;
  source: string;
  verify_script: string | null;
  review_status: string;
  claims_allowed: boolean;
  disproof_receipt?: DisproofReceipt | null;
  why_ladder: {
    what_changed: string;
    why_it_helps: string;
    why_that_matters: string;
    fundamental_limit: string;
    simple_picture: string;
    disproof_test: string;
  };
  mml: {
    layer_1: {
      question_and_purpose: string;
      everyday_words: string[];
      layer_1_plain_answer: string;
      answer_changing_condition: string;
    };
    layer_2: {
      familiar_situation: string;
      what_analogy_does_not_preserve: string;
      transfer: {
        puzzle: string;
        rubric: { strong: string; partial: string; misconception: string };
      };
    };
    layer_3: {
      precise_terms: { term: string; plain_meaning: string }[];
      evidence: { source_anchors: string[]; evidence_boundaries: string; verify_script?: string | null };
    };
  };
}

export interface ExperimentItem {
  id: string;
  title: string;
  script: string;
  script_sha256: string;
  runtime_tier: string;
  fundamental_limit: string;
  theme: string;
  subtheme: string;
  seed: number;
  status: string;
  plain_verdict: string;
  disproof_condition: string;
  metrics: DisproofMetric[];
  sliders: { name: string; label: string; min: number; max: number; step: number; default: number; unit: string; break_point: number | null }[];
  expected_behavior: string;
  linked_signal_ids: string[];
}

export interface AdvisorResponse {
  session_id: string;
  primary_limit: string;
  secondary_limits: string[];
  plain_diagnosis: string;
  candidate_approaches: {
    signal_id: string;
    title: string;
    arena: string;
    org: string;
    review_status: string;
    claims_allowed: boolean;
    why_it_helps: string;
    where_it_breaks: string;
    disproof_test: string;
  }[];
  recommended_disproof_experiments: {
    experiment_id: string;
    title: string;
    runtime_tier: string;
    suggested_params: Record<string, number>;
  }[];
  ungrounded_citations_blocked: number;
}

const API_BASE = '/api/v1';

async function fetchJson<T>(path: string, init?: RequestInit): Promise<T> {
  const res = await fetch(`${API_BASE}${path}`, {
    headers: { 'Content-Type': 'application/json' },
    ...init,
  });
  if (!res.ok) {
    throw new Error(`API ${res.status}: ${await res.text()}`);
  }
  return res.json() as Promise<T>;
}

export const api = {
  health: () => fetchJson<{ status: string; signals: number; experiments: number; verified_claims: number }>('/health'),
  radar: (snapshot = '2026-12') => fetchJson<any>(`/trends/radar?snapshot=${encodeURIComponent(snapshot)}`),
  diff: (oldS = '2026-11', newS = '2026-12') => fetchJson<any>(`/trends/diff?old=${oldS}&new=${newS}`),
  bridges: () => fetchJson<{ bridges: any[] }>('/trends/bridges'),
  signals: (params: Record<string, string>) => {
    const qs = new URLSearchParams(Object.entries(params).filter(([, v]) => v !== '')).toString();
    return fetchJson<{ total: number; items: SignalAtom[] }>(`/signals?${qs}`);
  },
  diagnose: (problem_statement: string) =>
    fetchJson<AdvisorResponse>('/advisor/diagnose', {
      method: 'POST',
      body: JSON.stringify({ problem_statement }),
    }),
  experiments: (limit = '') =>
    fetchJson<{ total: number; experiments: ExperimentItem[] }>(
      `/disproof/experiments${limit ? `?limit=${encodeURIComponent(limit)}` : ''}`
    ),
  runDisproof: (experiment_id: string) =>
    fetchJson<any>('/disproof/run', { method: 'POST', body: JSON.stringify({ experiment_id }) }),
  sweepDisproof: (experiment_id: string, param_name?: string) =>
    fetchJson<any>('/disproof/sweep', {
      method: 'POST',
      body: JSON.stringify({ experiment_id, param_name, steps: 9 }),
    }),
  nextPuzzle: (limit = '', arena = '') =>
    fetchJson<any>(`/learning/next-puzzle?limit=${encodeURIComponent(limit)}&arena=${encodeURIComponent(arena)}`),
  submitAttempt: (signal_id: string, user_answer: string, grade: string) =>
    fetchJson<any>('/learning/attempt', {
      method: 'POST',
      body: JSON.stringify({ signal_id, user_answer, grade }),
    }),
  reviewQueue: (mode = 'lab_first') =>
    fetchJson<{ total_pending: number; items: SignalAtom[] }>(`/reviews/queue?mode=${encodeURIComponent(mode)}`),
  submitReview: (signal_id: string, decision: 'accept' | 'revise' | 'reject', reviewer_id: string, note: string) =>
    fetchJson<any>('/reviews', {
      method: 'POST',
      body: JSON.stringify({ signal_id, decision, reviewer_id, note }),
    }),
};
