"use client";

import { Area, AreaChart, CartesianGrid, ResponsiveContainer, Tooltip, XAxis, YAxis } from "recharts";
import type { TelemetryHistoryPoint } from "@/types/api";

export function TelemetryTrend({ data, metric, label, unit }: { data: TelemetryHistoryPoint[]; metric: "average_temperature" | "average_utilization" | "total_power_usage"; label: string; unit: string }) {
  const chartData = data.map((item) => ({ ...item, time: new Date(item.timestamp).toLocaleTimeString([], { minute: "2-digit", second: "2-digit" }) }));
  return <div className="h-64 w-full"><ResponsiveContainer width="100%" height="100%"><AreaChart data={chartData} margin={{ top: 10, right: 6, left: -20, bottom: 0 }}><defs><linearGradient id={`fill-${metric}`} x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stopColor="#70bdf2" stopOpacity={0.35} /><stop offset="100%" stopColor="#70bdf2" stopOpacity={0.01} /></linearGradient></defs><CartesianGrid vertical={false} stroke="rgba(143,168,190,.1)" /><XAxis dataKey="time" tickLine={false} axisLine={false} tick={{ fill: "#7891a7", fontSize: 11 }} minTickGap={24} /><YAxis tickLine={false} axisLine={false} tick={{ fill: "#7891a7", fontSize: 11 }} /><Tooltip contentStyle={{ background: "#0a1727", border: "1px solid rgba(112,189,242,.22)", borderRadius: 12 }} labelStyle={{ color: "#8fa8be" }} formatter={(value) => [`${Number(value).toFixed(1)}${unit}`, label]} /><Area type="monotone" dataKey={metric} stroke="#70bdf2" strokeWidth={2.2} fill={`url(#fill-${metric})`} isAnimationActive={false} /></AreaChart></ResponsiveContainer></div>;
}
