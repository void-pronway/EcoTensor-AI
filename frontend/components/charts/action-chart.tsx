"use client";

import { Cell, Pie, PieChart, ResponsiveContainer, Tooltip } from "recharts";

export function ActionChart({ counts }: { counts: Record<string, number> }) {
  const data = Object.entries(counts).map(([name, value]) => ({ name, value }));
  const colors = ["#70bdf2", "#35d49a", "#f2b84b", "#f06b78", "#48d4e8"];
  if (!data.length) return <div className="grid h-56 place-items-center text-sm text-[var(--muted)]">No decision distribution yet</div>;
  return <div className="h-56"><ResponsiveContainer width="100%" height="100%"><PieChart><Pie data={data} dataKey="value" nameKey="name" innerRadius={48} outerRadius={78} paddingAngle={3}>{data.map((_, index) => <Cell key={index} fill={colors[index % colors.length]} />)}</Pie><Tooltip contentStyle={{ background: "#0a1727", border: "1px solid rgba(112,189,242,.22)", borderRadius: 12 }} /></PieChart></ResponsiveContainer></div>;
}
