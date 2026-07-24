export function EcoScore({ score, rating, size = "large" }: { score: number; rating: string; size?: "small" | "large" }) {
  const dimension = size === "large" ? "h-40 w-40" : "h-28 w-28";
  return <div className={`relative grid ${dimension} place-items-center rounded-full`} style={{ background: `conic-gradient(#48d4e8 ${score * 3.6}deg, rgba(255,255,255,.07) 0deg)` }}><div className="absolute inset-[9px] rounded-full bg-[#081525]" /><div className="relative text-center"><div className={`metric-number font-semibold ${size === "large" ? "text-4xl" : "text-2xl"}`}>{score}</div><div className="text-[10px] uppercase tracking-[.16em] text-[var(--muted)]">EcoScore</div><div className="mt-1 text-xs font-semibold text-[var(--cyan)]">{rating}</div></div></div>;
}
