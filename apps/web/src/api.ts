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

export interface LibraryPillar {
  slug: string;
  title: string;
  fundamental_limit: string;
  everyday_words: string[];
  question_and_purpose: string;
  layer_1_plain_answer: string;
  why_ladder: Record<string, string>;
  familiar_situation: { example?: string; what_analogy_does_not_preserve?: string };
  boundary: string;
  survey_markdown: string;
  podcast_prompt: string;
  lab?: {
    lab_id: string;
    topic: string;
    fundamental_limit: string;
    passed: boolean;
    metrics: Record<string, number | string>;
    takeaway: string;
  } | null;
  review_status: string;
  claims_allowed: boolean;
}

export interface CourseSummary {
  repo: string;
  title: string;
  domain: string;
  mml_count: number;
  survey_count: number;
  lab_count: number;
  site_pages: number;
  github_url: string;
  limit_counts: Record<string, number>;
  has_notebooklm: boolean;
}

export interface CourseCatalog {
  total_courses: number;
  total_mml: number;
  total_surveys: number;
  total_labs: number;
  courses: CourseSummary[];
}

export interface CoursePacket {
  id: string;
  slug: string;
  title: string;
  fundamental_limit: string;
  review_status: string;
  claims_allowed: boolean;
  source: string;
  sha256: string;
  inspection_scope: string;
  why_ladder: Record<string, string>;
  mml: {
    question_and_purpose: string;
    everyday_words: string[];
    layer_1_plain_answer: string;
    answer_changing_condition: string;
    familiar_situation: string;
    what_analogy_does_not_preserve: string;
  };
}

export interface CourseSurvey {
  slug: string;
  title: string;
  survey_markdown: string;
  mml_packet?: CoursePacket | null;
  lab_file?: string | null;
  lab_metrics?: Record<string, any> | null;
  notebooklm_prompt: string;
}

export interface CourseDetail {
  repo: string;
  title: string;
  domain: string;
  github_url: string;
  mml_count: number;
  survey_count: number;
  lab_count: number;
  surveys: CourseSurvey[];
  packets: CoursePacket[];
  labs: { id: string; path: string; metrics?: Record<string, any> | null }[];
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
  sliders: {
    name: string;
    label: string;
    min: number;
    max: number;
    step: number;
    default: number;
    unit: string;
    break_point: number | null;
  }[];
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

export interface LandscapeApproach {
  id: string;
  title: string;
  arena: string;
  org: string;
  date: string;
  fundamental_limit: string;
  what_changed: string;
  why_it_helps: string;
  disproof_test: string;
  claims_allowed: boolean;
  disproof_receipt?: DisproofReceipt | null;
}

export interface LandscapeSubtheme {
  id: string;
  slug: string;
  description: string;
  total_signals: number;
  primary_limit: string;
  limit_counts: Record<string, number>;
  arena_counts: Record<string, number>;
  research_problem: string;
  approaches: LandscapeApproach[];
}

export interface LandscapeTheme {
  id: string;
  label: string;
  description: string;
  total_signals: number;
  subtheme_count: number;
  arenas_present: string[];
  subthemes: LandscapeSubtheme[];
}

export interface FindingsLedgerEntry {
  paper_id: string;
  title: string;
  theme: string;
  subtheme: string;
  fundamental_limit: string;
  what_changed: string;
  measured_delta: string;
  where_it_breaks: string;
  source_sha256: string;
  linked_mml_slug: string;
  linked_lab_id: string;
}

export interface FrontierLandscapeData {
  total_themes: number;
  total_subthemes: number;
  total_signals: number;
  themes: LandscapeTheme[];
  findings_ledger: FindingsLedgerEntry[];
}

const API_BASE = '/api/v1';
let staticCache: Promise<any> | null = null;

async function loadStaticBundle(): Promise<any> {
  if (!staticCache) {
    staticCache = fetch('./static-bundle.json').then((r) => (r.ok ? r.json() : null));
  }
  return staticCache;
}

async function fetchJson<T>(path: string, init?: RequestInit): Promise<T> {
  const res = await fetch(`${API_BASE}${path}`, {
    headers: { 'Content-Type': 'application/json' },
    ...init,
  });
  if (!res.ok) {
    throw new Error(`API ${res.status}`);
  }
  return res.json() as Promise<T>;
}

async function withStaticFallback<T>(apiFn: () => Promise<T>, staticSelector: (bundle: any) => T): Promise<T> {
  try {
    return await apiFn();
  } catch {
    const b = await loadStaticBundle();
    if (!b) throw new Error('Neither live API nor static-bundle.json available');
    return staticSelector(b);
  }
}

export const api = {
  health: () =>
    withStaticFallback(
      () => fetchJson<{ status: string; signals: number; experiments: number; verified_claims: number }>('/health'),
      (b) => b.health
    ),
  library: () =>
    withStaticFallback(
      () => fetchJson<{ total_pillars: number; drive_folder_url: string; pillars: LibraryPillar[] }>('/library'),
      (b) => b.library
    ),
  courses: () =>
    withStaticFallback(
      () => fetchJson<CourseCatalog>('/courses'),
      (b) => b.courses ?? { total_courses: 0, total_mml: 0, total_surveys: 0, total_labs: 0, courses: [] }
    ),
  courseDetail: async (repo: string): Promise<CourseDetail> => {
    try {
      return await fetchJson<CourseDetail>(`/courses/${encodeURIComponent(repo)}`);
    } catch {
      const res = await fetch(`./courses/${encodeURIComponent(repo)}.json`);
      if (!res.ok) throw new Error(`Course ${repo} not found`);
      return res.json() as Promise<CourseDetail>;
    }
  },
  radar: (snapshot = '2026-12') =>
    withStaticFallback(
      () => fetchJson<any>(`/trends/radar?snapshot=${encodeURIComponent(snapshot)}`),
      (b) => b.radar
    ),
  diff: (oldS = '2026-11', newS = '2026-12') =>
    withStaticFallback(
      () => fetchJson<any>(`/trends/diff?old=${oldS}&new=${newS}`),
      (b) => b.diff
    ),
  bridges: () =>
    withStaticFallback(
      () => fetchJson<{ bridges: any[] }>('/trends/bridges'),
      (b) => b.bridges
    ),
  landscape: () =>
    withStaticFallback(
      () => fetchJson<FrontierLandscapeData>('/trends/landscape'),
      (b) => b.landscape ?? { total_themes: 0, total_subthemes: 0, total_signals: 0, themes: [], findings_ledger: [] }
    ),
  signals: (params: Record<string, string>) => {
    const qs = new URLSearchParams(Object.entries(params).filter(([, v]) => v !== '')).toString();
    return withStaticFallback(
      () => fetchJson<{ total: number; items: SignalAtom[] }>(`/signals?${qs}`),
      (b) => {
        let items: SignalAtom[] = b.signals.items;
        if (params.arena) items = items.filter((i) => i.arena === params.arena);
        if (params.limit) items = items.filter((i) => i.fundamental_limit === params.limit);
        if (params.lab_verified_only === 'true') items = items.filter((i) => !!i.disproof_receipt);
        if (params.q) {
          const ql = params.q.toLowerCase();
          items = items.filter((i) => `${i.title} ${i.org} ${i.subtheme}`.toLowerCase().includes(ql));
        }
        return { total: items.length, items };
      }
    );
  },
  diagnose: (problem_statement: string) =>
    fetchJson<AdvisorResponse>('/advisor/diagnose', {
      method: 'POST',
      body: JSON.stringify({ problem_statement }),
    }),
  experiments: (limit = '') =>
    withStaticFallback(
      () =>
        fetchJson<{ total: number; experiments: ExperimentItem[] }>(
          `/disproof/experiments${limit ? `?limit=${encodeURIComponent(limit)}` : ''}`
        ),
      (b) => {
        const items = limit
          ? b.experiments.experiments.filter((e: ExperimentItem) => e.fundamental_limit === limit)
          : b.experiments.experiments;
        return { total: items.length, experiments: items };
      }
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
