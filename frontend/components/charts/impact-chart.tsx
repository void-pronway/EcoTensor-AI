"use client";

import { Bar, BarChart, CartesianGrid, ResponsiveContainer, Tooltip, XAxis, YAxis } from "recharts";

export function ImpactComparisonChart({ baselinePower, optimizedPower, baselineTemp, optimizedTemp }: { baselinePower: number; optimizedPower: number; baselineTemp: number; optimizedTemp: number }) {
  const data = [
    { metric: "Power (W)", Baseline: baselinePower, Optimized: optimizedPower },
    { metric: "Temperature (°C)", Baseline: baselineTemp, Optimized: optimizedTemp },
  ];
  return <div className="h-72"><ResponsiveContainer width="100%" height="100%"><BarChart data={data} margin={{ top: 8, right: 8, left: -20, bottom: 4 }}><CartesianGrid vertical={false} stroke="rgba(143,168,190,.1)" /><XAxis dataKey="metric" axisLine={false} tickLine={false} tick={{ fill: "#8fa8be", fontSize: 12 }} /><YAxis axisLine={false} tickLine={false} tick={{ fill: "#8fa8be", fontSize: 11 }} /><Tooltip contentStyle={{ background: "#0a1727", border: "1px solid rgba(112,189,242,.22)", borderRadius: 12 }} /><Bar dataKey="Baseline" fill="#f06b78" radius={[7,7,0,0]} /><Bar dataKey="Optimized" fill="#35d49a" radius={[7,7,0,0]} /></BarChart></ResponsiveContainer></div>;
}
