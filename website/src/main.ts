import "./base.css";
import "./site.css";
import { loadData, type StudyData } from "./data";
import { readPrefs, writePrefs } from "./prefs";
import { Playback, reducedMotion } from "./playback";
import { downloadJson } from "./export";

interface Router { peer: string; stuck: number; received: number; rate_pct: number; flagged: boolean; on_paper_list: boolean; days: number | null; hours: number | null; paper_table5_pct: { "90": string; "180": string } | null; claim: string }
interface Rule { min_rate_pct: number; min_stuck: number; threshold_min: number }
type Site = StudyData & { routers: Router[]; rule: Rule };

const PREFS_KEY = "study-019-bench";
const status = document.querySelector<HTMLElement>("#status")!;
const errorBox = document.querySelector<HTMLElement>("#error")!;
const app = document.querySelector<HTMLElement>("#app")!;
const $ = <T extends HTMLElement>(sel: string) => document.querySelector<T>(sel)!;

let data: Site;
let prefs = { peer: "176.119.234.201", compare: "2a06:1280:ae02::1" };
let playback: Playback | undefined;

const fmt = (r: Router) => `${r.stuck} of ${r.received} (${r.rate_pct}%)`;
const byPeer = (p: string) => data.routers.find((r) => r.peer === p) ?? data.routers[0];
const passes = (r: Router) => r.rate_pct >= data.rule.min_rate_pct && r.stuck >= data.rule.min_stuck;

function el(tag: string, text: string, cls?: string): HTMLElement {
  const e = document.createElement(tag);
  e.textContent = text;
  if (cls) e.className = cls;
  return e;
}

function renderList(): void {
  const list = $("#router-list");
  list.replaceChildren(...data.routers.map((r) => {
    const b = document.createElement("button");
    b.type = "button";
    b.dataset.peer = r.peer;
    b.setAttribute("aria-pressed", String(r.peer === prefs.peer));
    b.append(el("span", r.peer, "mono"), el("span", r.flagged ? "flagged" : "not flagged", r.flagged ? "tag stuck-mark" : "tag muted"));
    b.addEventListener("click", () => { prefs.peer = r.peer; if (prefs.compare === r.peer) prefs.compare = data.routers.find((x) => x.peer !== r.peer)!.peer; save(); renderBench(); });
    return b;
  }));
}

function stepTexts(r: Router): string[] {
  return [
    `Received ${r.received} beacon announcements on rrc25`,
    `${r.stuck} still announced ${data.rule.threshold_min} minutes after withdrawal`,
    `Stuck rate ${r.rate_pct}% against the rule's ${data.rule.min_rate_pct}%: ${r.rate_pct >= data.rule.min_rate_pct ? "at or above" : "below"}`,
    `${r.stuck} stuck against the minimum of ${data.rule.min_stuck}: ${passes(r) ? "flagged" : "not flagged"}`,
  ];
}

function renderBench(): void {
  const r = byPeer(prefs.peer);
  document.querySelectorAll<HTMLButtonElement>("#router-list button").forEach((b) => b.setAttribute("aria-pressed", String(b.dataset.peer === r.peer)));
  $("#sheet-title").textContent = `Evidence for ${r.peer}`;
  const rows: [string, string][] = [
    ["Received", `${r.received} beacon announcements`],
    ["Stuck at 90 minutes", fmt(r)],
    ["Days with a stuck route", r.days === null ? "not in the saved results" : `${r.days} of 3`],
    ["Distinct UTC hours", r.hours === null ? "not in the saved results" : String(r.hours)],
    ["On the paper's list", r.on_paper_list ? "yes" : "no"],
    ["Claim", r.claim],
  ];
  $("#evidence").replaceChildren(...rows.flatMap(([k, v]) => [el("dt", k), el("dd", v)]));
  const v = $("#verdict");
  v.textContent = passes(r) ? "Verdict: flagged by the rule" : "Verdict: not flagged by the rule";
  v.classList.toggle("stuck-mark", passes(r));

  const sel = $<HTMLSelectElement>("#compare");
  sel.replaceChildren(...data.routers.filter((x) => x.peer !== r.peer).map((x) => { const o = document.createElement("option"); o.value = x.peer; o.textContent = x.peer; return o; }));
  if (!data.routers.some((x) => x.peer === prefs.compare && x.peer !== r.peer)) prefs.compare = sel.options[0].value;
  sel.value = prefs.compare;
  renderCompare();

  $("#steps").replaceChildren(...stepTexts(r).map((t) => el("li", t)));
  playback?.pause();
  playback = new Playback(4, 1200, showStep, (s) => { $("#playstate").textContent = s; });
  if (reducedMotion.matches) { showStep(3); $("#playstate").textContent = "all steps shown"; } else showStep(-1);
  renderChart();
}

function renderCompare(): void {
  const a = byPeer(prefs.peer);
  const b = byPeer(prefs.compare);
  $("#compare-result").textContent = `${a.peer}: ${fmt(a)}, ${passes(a) ? "flagged" : "not flagged"}. ${b.peer}: ${fmt(b)}, ${passes(b) ? "flagged" : "not flagged"}.`;
}

function showStep(i: number): void {
  document.querySelectorAll<HTMLElement>("#steps li").forEach((li, j) => { li.classList.toggle("on", j <= i); li.toggleAttribute("aria-current", j === i); });
}

const NS = "http://www.w3.org/2000/svg";
function svg(tag: string, attrs: Record<string, string | number>, text?: string): SVGElement {
  const e = document.createElementNS(NS, tag);
  for (const [k, v] of Object.entries(attrs)) e.setAttribute(k, String(v));
  if (text) e.textContent = text;
  return e;
}

function renderChart(): void {
  const W = 640, left = 190, right = 24, rowH = 40, top = 24;
  const rows = data.routers.length;
  const H = top + rows * rowH + 40;
  const max = 12;
  const x = (pct: number) => left + (pct / max) * (W - left - right);
  const root = svg("svg", { viewBox: `0 0 ${W} ${H}`, width: W, height: H, role: "img", "aria-label": `Stuck rate at 90 minutes for ${data.routers.length} rrc25 routers against the ${data.rule.min_rate_pct}% rule line, with a hollow tick at the paper's Table 5 value at 1.5 hours for each router the paper lists` });
  for (const t of [0, 3, 6, 9, 12]) {
    root.append(svg("line", { x1: x(t), x2: x(t), y1: top - 8, y2: H - 32, class: "grid" }));
    root.append(svg("text", { x: x(t), y: H - 12, "text-anchor": "middle", class: "axis" }, `${t}%`));
  }
  root.append(svg("line", { x1: x(data.rule.min_rate_pct), x2: x(data.rule.min_rate_pct), y1: top - 12, y2: H - 32, class: "rule" }));
  root.append(svg("text", { x: x(data.rule.min_rate_pct) + 6, y: top - 2, class: "rule-label" }, `rule ${data.rule.min_rate_pct}%`));
  data.routers.forEach((r, i) => {
    const y = top + 16 + i * rowH;
    root.append(svg("text", { x: left - 12, y: y + 5, "text-anchor": "end", class: r.peer === prefs.peer ? "label current" : "label" }, r.peer));
    root.append(svg("circle", { cx: x(r.rate_pct), cy: y, r: r.peer === prefs.peer ? 8 : 6, class: r.flagged ? "dot stuck" : "dot" }));
    if (r.paper_table5_pct) root.append(svg("rect", { x: x(Number(r.paper_table5_pct["90"])) - 2, y: y - 12, width: 4, height: 24, class: "tick" }));
    root.append(svg("text", { x: x(r.rate_pct) + 12, y: y + 5, class: "value" }, `${r.rate_pct}%`));
  });
  $("#chart").replaceChildren(root);
}

function renderClaims(): void {
  $("#claims").replaceChildren(...data.claims.map((c) => { const li = document.createElement("li"); li.append(el("span", c.id, "mono"), document.createTextNode(` ${c.text} `), el("span", `(${c.label ?? "no label"})`, "muted")); return li; }));
}

function save(): void { writePrefs(PREFS_KEY, prefs); }

function render(d: StudyData): void {
  data = d as unknown as Site;
  if (!Array.isArray(data.routers) || !data.rule) throw new Error("unexpected data shape");
  const saved = readPrefs(PREFS_KEY, prefs);
  if (data.routers.some((r) => r.peer === saved.peer)) prefs.peer = saved.peer;
  if (data.routers.some((r) => r.peer === saved.compare)) prefs.compare = saved.compare;
  renderList();
  renderBench();
  renderClaims();
}

async function start(): Promise<void> {
  status.setAttribute("aria-busy", "true");
  status.textContent = "Loading saved results";
  errorBox.hidden = true;
  try {
    render(await loadData());
    app.hidden = false;
    app.setAttribute("data-ready", "");
    status.setAttribute("aria-busy", "false");
    status.textContent = "Saved results loaded";
  } catch {
    status.setAttribute("aria-busy", "false");
    status.textContent = "";
    errorBox.hidden = false;
  }
}

$("#compare").addEventListener("change", (e) => { prefs.compare = (e.target as HTMLSelectElement).value; save(); renderCompare(); });
$("#play").addEventListener("click", () => { showStep(-1); playback?.reset(); playback?.play(); });
$("#pause").addEventListener("click", () => playback?.pause());
$("#reset").addEventListener("click", () => playback?.reset());
$("#export").addEventListener("click", () => {
  const r = byPeer(prefs.peer);
  const c = byPeer(prefs.compare);
  downloadJson(`router-verdict-${r.peer.replace(/[^0-9a-z]+/gi, "-")}.json`, {
    kind: "router-verdict",
    setting: { collector: "rrc25", days: ["2024-06-07", "2024-06-08", "2024-06-09"], threshold_min: data.rule.threshold_min },
    rule: data.rule,
    router: { peer: r.peer, stuck: r.stuck, received: r.received, rate_pct: r.rate_pct, verdict: passes(r) ? "flagged" : "not flagged" },
    compared_with: { peer: c.peer, stuck: c.stuck, received: c.received, rate_pct: c.rate_pct, verdict: passes(c) ? "flagged" : "not flagged" },
  }, data, ["C2", "C4", r.claim, c.claim].filter((v, i, a) => a.indexOf(v) === i));
});
document.querySelector("#retry")!.addEventListener("click", () => void start());
void start();
