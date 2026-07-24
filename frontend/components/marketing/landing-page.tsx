"use client";

import Image from "next/image";
import Link from "next/link";
import { motion } from "motion/react";
import {
  ArrowRight,
  BarChart3,
  BrainCircuit,
  CheckCircle2,
  ChevronRight,
  Cpu,
  Eye,
  Gauge,
  Leaf,
  Menu,
  ShieldCheck,
  Sparkles,
  Thermometer,
  TimerReset,
  Workflow,
  X,
} from "lucide-react";
import { useState } from "react";
import { Logo } from "@/components/layout/logo";
import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";

const workflow = [
  { label: "Sense", detail: "Read temperature, utilization, power, idle time, and workload urgency.", icon: Gauge },
  { label: "Score", detail: "Calculate risk and a transparent 0–100 EcoScore for every placement.", icon: BarChart3 },
  { label: "Decide", detail: "Select the safest eligible GPU and operating action.", icon: BrainCircuit },
  { label: "Explain", detail: "Show the operator exactly why the recommendation is safe.", icon: Eye },
];

const features = [
  { title: "Deadline-safe sustainability", description: "Energy saving never overrides urgent workload, thermal, or deadline protection.", icon: ShieldCheck },
  { title: "Multi-factor EcoScore", description: "A single explainable score connects efficiency, capacity, temperature, and risk.", icon: Sparkles },
  { title: "Human-in-the-loop control", description: "Operators approve, reject, or escalate every recommendation before action.", icon: Workflow },
  { title: "Before-versus-after impact", description: "Translate decisions into simulated power, energy, cost, and thermal outcomes.", icon: Leaf },
];

export function LandingPage() {
  const [menuOpen, setMenuOpen] = useState(false);
  return <div className="overflow-hidden">
    <div className="pointer-events-none absolute inset-x-0 top-0 -z-10 h-[54rem] grid-bg" />
    <header className="fixed inset-x-0 top-0 z-50 border-b border-white/[.06] bg-[#050c16]/75 backdrop-blur-xl">
      <div className="mx-auto flex h-18 max-w-7xl items-center justify-between px-4 md:px-6">
        <Logo />
        <nav className="hidden items-center gap-7 text-sm text-[var(--muted)] md:flex">
          <a href="#workflow" className="transition hover:text-white">How it works</a>
          <a href="#features" className="transition hover:text-white">Why EcoTensor</a>
          <a href="#demo" className="transition hover:text-white">Demo scenario</a>
          <a href="#architecture" className="transition hover:text-white">Architecture</a>
        </nav>
        <div className="hidden md:block"><Link href="/console"><Button>Launch console <ArrowRight className="h-4 w-4" /></Button></Link></div>
        <button className="rounded-lg border border-[var(--border)] p-2 md:hidden" onClick={() => setMenuOpen(!menuOpen)} aria-label="Toggle menu">{menuOpen ? <X className="h-5 w-5" /> : <Menu className="h-5 w-5" />}</button>
      </div>
      {menuOpen && <div className="border-t border-[var(--border)] bg-[#06111f] px-4 py-4 md:hidden"><div className="flex flex-col gap-3 text-sm text-[var(--muted)]"><a href="#workflow" onClick={() => setMenuOpen(false)}>How it works</a><a href="#features" onClick={() => setMenuOpen(false)}>Why EcoTensor</a><a href="#demo" onClick={() => setMenuOpen(false)}>Demo scenario</a><Link href="/console" onClick={() => setMenuOpen(false)} className="mt-2 rounded-xl bg-[var(--brand)] px-4 py-3 text-center font-semibold text-white">Launch console</Link></div></div>}
    </header>

    <main>
      <section className="relative mx-auto grid min-h-[50rem] max-w-7xl items-center gap-12 px-4 pb-24 pt-36 md:px-6 lg:grid-cols-[1.05fr_.95fr] lg:pt-28">
        <motion.div initial={{ opacity: 0, y: 24 }} animate={{ opacity: 1, y: 0 }} transition={{ duration: .65 }}>
          <Badge tone="brand"><span className="h-1.5 w-1.5 rounded-full bg-[var(--cyan)] animate-pulse" />AI infrastructure decision intelligence</Badge>
          <h1 className="mt-7 max-w-4xl text-5xl font-semibold leading-[1.04] tracking-[-.045em] md:text-7xl">Run smarter GPUs.<br /><span className="text-gradient">Explain every decision.</span></h1>
          <p className="mt-7 max-w-2xl text-lg leading-8 text-[var(--muted)]">EcoTensor AI converts GPU telemetry, thermal conditions, workload urgency, and operating policy into transparent, deadline-safe infrastructure recommendations.</p>
          <div className="mt-9 flex flex-col gap-3 sm:flex-row"><Link href="/console"><Button className="w-full px-6 py-3 sm:w-auto">Launch interactive demo <ArrowRight className="h-4 w-4" /></Button></Link><a href="#workflow"><Button variant="secondary" className="w-full px-6 py-3 sm:w-auto">Explore the workflow <ChevronRight className="h-4 w-4" /></Button></a></div>
          <div className="mt-9 flex flex-wrap gap-x-6 gap-y-3 text-sm text-[var(--muted)]">{["Synthetic live telemetry", "Human approval", "Explainable EcoScore"].map((item) => <span key={item} className="flex items-center gap-2"><CheckCircle2 className="h-4 w-4 text-[var(--success)]" />{item}</span>)}</div>
        </motion.div>

        <motion.div initial={{ opacity: 0, scale: .96 }} animate={{ opacity: 1, scale: 1 }} transition={{ duration: .8, delay: .12 }} className="relative mx-auto w-full max-w-2xl">
          <div className="absolute -inset-20 -z-10 rounded-full bg-[rgba(47,127,211,.13)] blur-3xl" />
          <div className="glass glow-border relative overflow-hidden rounded-[2rem] p-5 md:p-6">
            <div className="scan-line pointer-events-none absolute inset-x-0 top-0 h-20 bg-gradient-to-b from-transparent via-[rgba(72,212,232,.09)] to-transparent" />
            <div className="flex items-center justify-between border-b border-[var(--border)] pb-4"><div className="flex items-center gap-3"><div className="grid h-10 w-10 place-items-center rounded-xl bg-[rgba(47,127,211,.12)]"><BrainCircuit className="h-5 w-5 text-[var(--brand-bright)]" /></div><div><p className="text-sm font-semibold">Live recommendation</p><p className="text-xs text-[var(--muted)]">NovaCart flash-sale inference</p></div></div><Badge tone="success">Placement safe</Badge></div>
            <div className="grid gap-4 py-5 sm:grid-cols-[auto_1fr]"><div className="grid h-32 w-32 place-items-center rounded-full bg-[conic-gradient(#48d4e8_316.8deg,rgba(255,255,255,.06)_0)] p-2"><div className="grid h-full w-full place-items-center rounded-full bg-[#081525] text-center"><div><div className="metric-number text-4xl font-semibold">88</div><div className="text-[10px] uppercase tracking-[.16em] text-[var(--muted)]">EcoScore</div><div className="mt-1 text-xs text-[var(--cyan)]">Excellent</div></div></div></div><div className="rounded-2xl border border-[rgba(53,212,154,.2)] bg-[rgba(53,212,154,.055)] p-4"><p className="text-xs font-semibold uppercase tracking-[.14em] text-[var(--success)]">Recommended action</p><p className="mt-2 text-2xl font-semibold">Run now on GPU-3</p><p className="mt-2 text-sm leading-6 text-[var(--muted)]">Deadline and workload risk are unsafe for delay. GPU-3 is the strongest thermally safe placement.</p></div></div>
            <div className="grid gap-3 sm:grid-cols-4">{[{label:"Thermal",value:"Low",tone:"text-[var(--success)]"},{label:"Deadline",value:"High",tone:"text-[var(--danger)]"},{label:"Workload",value:"Critical",tone:"text-[var(--danger)]"},{label:"Energy waste",value:"High",tone:"text-[var(--warning)]"}].map((item) => <div key={item.label} className="rounded-xl bg-white/[.03] p-3"><p className="text-[10px] uppercase tracking-[.12em] text-[var(--muted)]">{item.label}</p><p className={`mt-1 text-sm font-semibold ${item.tone}`}>{item.value}</p></div>)}</div>
            <div className="mt-4 flex items-center justify-between rounded-xl border border-[var(--border)] bg-black/10 p-3 text-xs text-[var(--muted)]"><span>Sense → Score → Decide → Explain</span><span className="text-white">Operator approval required</span></div>
          </div>
        </motion.div>
      </section>

      <section className="border-y border-[var(--border)] bg-white/[.018]"><div className="mx-auto grid max-w-7xl gap-5 px-4 py-8 md:grid-cols-4 md:px-6">{[{value:"4",label:"GPU risk dimensions"},{value:"3",label:"Operating modes"},{value:"0–100",label:"Explainable EcoScore"},{value:"2s",label:"Telemetry refresh"}].map((item) => <div key={item.label} className="text-center md:border-r md:border-[var(--border)] md:last:border-0"><p className="metric-number text-3xl font-semibold text-gradient">{item.value}</p><p className="mt-1 text-sm text-[var(--muted)]">{item.label}</p></div>)}</div></section>

      <section id="workflow" className="mx-auto max-w-7xl px-4 py-28 md:px-6"><div className="max-w-3xl"><p className="text-xs font-semibold uppercase tracking-[.2em] text-[var(--brand-bright)]">Decision workflow</p><h2 className="mt-3 text-4xl font-semibold tracking-tight md:text-5xl">From raw telemetry to a defensible action.</h2><p className="mt-4 text-lg leading-8 text-[var(--muted)]">Monitoring tells you what is happening. EcoTensor AI tells you what the operator should consider doing—and why.</p></div><div className="mt-12 grid gap-4 lg:grid-cols-4">{workflow.map((item,index) => { const Icon=item.icon; return <motion.div key={item.label} initial={{opacity:0,y:18}} whileInView={{opacity:1,y:0}} viewport={{once:true,margin:"-80px"}} transition={{delay:index*.08}} className="glass relative rounded-2xl p-6"><div className="flex items-center justify-between"><div className="grid h-11 w-11 place-items-center rounded-xl bg-[rgba(47,127,211,.12)] text-[var(--brand-bright)]"><Icon className="h-5 w-5" /></div><span className="text-xs font-semibold text-[var(--muted)]">0{index+1}</span></div><h3 className="mt-8 text-xl font-semibold">{item.label}</h3><p className="mt-3 text-sm leading-6 text-[var(--muted)]">{item.detail}</p>{index<3 && <ChevronRight className="absolute -right-3 top-1/2 z-10 hidden h-6 w-6 text-[var(--brand-bright)] lg:block" />}</motion.div>; })}</div></section>

      <section id="features" className="border-y border-[var(--border)] bg-[#07111e]"><div className="mx-auto max-w-7xl px-4 py-28 md:px-6"><div className="grid gap-12 lg:grid-cols-[.85fr_1.15fr]"><div><p className="text-xs font-semibold uppercase tracking-[.2em] text-[var(--cyan)]">The product difference</p><h2 className="mt-3 text-4xl font-semibold tracking-tight md:text-5xl">Not another basic GPU scheduler.</h2><p className="mt-5 text-lg leading-8 text-[var(--muted)]">EcoTensor AI acts as a transparent infrastructure assistant. It balances performance, efficiency, thermal safety, and workload risk while keeping the operator in control.</p><div className="mt-8 rounded-2xl border border-[rgba(112,189,242,.2)] bg-[rgba(47,127,211,.07)] p-5"><p className="text-sm font-semibold text-white">Core safety principle</p><p className="mt-2 text-sm leading-6 text-[var(--muted)]">Energy optimization is allowed only when deadline, workload, and thermal risks remain inside safe boundaries.</p></div></div><div className="grid gap-4 sm:grid-cols-2">{features.map((feature) => { const Icon=feature.icon; return <div key={feature.title} className="glass rounded-2xl p-6 transition hover:-translate-y-1 hover:border-[var(--border-strong)]"><Icon className="h-6 w-6 text-[var(--brand-bright)]" /><h3 className="mt-5 text-lg font-semibold">{feature.title}</h3><p className="mt-3 text-sm leading-6 text-[var(--muted)]">{feature.description}</p></div>; })}</div></div></div></section>

      <section id="demo" className="mx-auto max-w-7xl px-4 py-28 md:px-6"><div className="grid items-center gap-12 lg:grid-cols-2"><div className="glass relative overflow-hidden rounded-[2rem] p-6 md:p-8"><div className="absolute right-0 top-0 h-44 w-44 rounded-full bg-[rgba(47,127,211,.12)] blur-3xl" /><div className="flex items-center justify-between"><div><Badge tone="warning">Hackathon demo</Badge><h3 className="mt-4 text-2xl font-semibold">NovaCart flash sale</h3></div><TimerReset className="h-9 w-9 text-[var(--warning)]" /></div><div className="mt-7 space-y-3">{[{gpu:"GPU-1",temp:"78°C",util:"85%",state:"High thermal risk"},{gpu:"GPU-2",temp:"48°C",util:"20%",state:"Safe"},{gpu:"GPU-3",temp:"35°C",util:"0%",state:"Best placement"},{gpu:"GPU-4",temp:"65°C",util:"70%",state:"Moderate"}].map((row) => <div key={row.gpu} className={`grid grid-cols-4 items-center rounded-xl border p-3 text-sm ${row.gpu==="GPU-3" ? "border-[rgba(53,212,154,.3)] bg-[rgba(53,212,154,.07)]" : "border-[var(--border)] bg-white/[.02]"}`}><span className="font-semibold">{row.gpu}</span><span className="text-[var(--muted)]">{row.temp}</span><span className="text-[var(--muted)]">{row.util}</span><span className={row.gpu==="GPU-3" ? "text-[var(--success)]" : "text-[var(--muted)]"}>{row.state}</span></div>)}</div></div><div><p className="text-xs font-semibold uppercase tracking-[.2em] text-[var(--brand-bright)]">Judge-ready story</p><h2 className="mt-3 text-4xl font-semibold tracking-tight md:text-5xl">Protect the deadline. Avoid the hotspot.</h2><p className="mt-5 text-lg leading-8 text-[var(--muted)]">A real-time NovaCart inference job has five minutes to finish. A naive decision sends it to an already busy inference GPU. EcoTensor AI compares every placement, excludes unsafe thermal choices, and selects GPU-3.</p><div className="mt-7 space-y-4">{["Strict workload and deadline risk block any delay.","GPU-3 provides the strongest thermally safe EcoScore.","The explanation separates placement safety from optimization permission."].map((item) => <div key={item} className="flex gap-3 text-sm leading-6 text-[var(--muted)]"><CheckCircle2 className="mt-1 h-4 w-4 shrink-0 text-[var(--success)]" />{item}</div>)}</div><Link href="/console/decisions" className="mt-8 inline-flex items-center gap-2 font-semibold text-[var(--brand-bright)]">Run the NovaCart decision <ArrowRight className="h-4 w-4" /></Link></div></div></section>

      <section id="architecture" className="border-y border-[var(--border)] bg-white/[.018]"><div className="mx-auto max-w-7xl px-4 py-28 md:px-6"><div className="text-center"><p className="text-xs font-semibold uppercase tracking-[.2em] text-[var(--cyan)]">System architecture</p><h2 className="mt-3 text-4xl font-semibold tracking-tight">A clean adapter over the existing decision engine.</h2><p className="mx-auto mt-4 max-w-3xl text-lg leading-8 text-[var(--muted)]">The new Next.js interface and FastAPI adapter do not replace the existing Python logic. They expose it safely to a modern browser experience.</p></div><div className="mx-auto mt-12 grid max-w-5xl gap-4 md:grid-cols-5">{[{label:"Telemetry",icon:Gauge},{label:"Risk + EcoScore",icon:BarChart3},{label:"Decision Engine",icon:BrainCircuit},{label:"FastAPI",icon:Workflow},{label:"Next.js Console",icon:Cpu}].map((item,index) => { const Icon=item.icon; return <div key={item.label} className="relative rounded-2xl border border-[var(--border)] bg-[#081625] p-5 text-center"><Icon className="mx-auto h-6 w-6 text-[var(--brand-bright)]" /><p className="mt-3 text-sm font-semibold">{item.label}</p>{index<4 && <ArrowRight className="absolute -right-3 top-1/2 hidden h-5 w-5 text-[var(--muted)] md:block" />}</div>; })}</div></div></section>

      <section className="mx-auto max-w-7xl px-4 py-28 md:px-6"><div className="glass relative overflow-hidden rounded-[2.2rem] px-6 py-14 text-center md:px-16"><div className="absolute inset-0 -z-10 bg-[radial-gradient(circle_at_50%_0%,rgba(47,127,211,.2),transparent_65%)]" /><Image src="/ecotensor-logo-v2.png" alt="EcoTensor AI mark" width={72} height={72} className="mx-auto h-16 w-16" /><h2 className="mx-auto mt-6 max-w-3xl text-4xl font-semibold tracking-tight md:text-5xl">Turn infrastructure telemetry into a decision judges remember.</h2><p className="mx-auto mt-5 max-w-2xl text-lg leading-8 text-[var(--muted)]">Explore the complete operator journey—from live cluster state to recommendation, human approval, impact, and audit history.</p><Link href="/console" className="mt-8 inline-block"><Button className="px-7 py-3">Open Mission Control <ArrowRight className="h-4 w-4" /></Button></Link></div></section>
    </main>

    <footer className="border-t border-[var(--border)]"><div className="mx-auto flex max-w-7xl flex-col gap-5 px-4 py-8 text-sm text-[var(--muted)] md:flex-row md:items-center md:justify-between md:px-6"><Logo /><p>Team Neural Nomads · Daffodil International University · Simulation prototype</p></div></footer>
  </div>;
}
