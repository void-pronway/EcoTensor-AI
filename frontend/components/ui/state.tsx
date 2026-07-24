import { AlertTriangle, Box, RefreshCw, ServerOff } from "lucide-react";
import { Button } from "@/components/ui/button";
import { Card } from "@/components/ui/card";

export function LoadingCards({ count = 4 }: { count?: number }) { return <div className="grid gap-4 sm:grid-cols-2 xl:grid-cols-4">{Array.from({ length: count }).map((_, i) => <div key={i} className="skeleton h-32 rounded-2xl" />)}</div>; }
export function LoadingPanel({ className = "h-80" }: { className?: string }) { return <div className={`skeleton rounded-2xl ${className}`} />; }
export function ErrorState({ message, retry }: { message?: string; retry?: () => void }) { return <Card className="border-[rgba(240,107,120,.28)] p-7 text-center"><ServerOff className="mx-auto h-9 w-9 text-[var(--danger)]" /><h3 className="mt-4 text-lg font-semibold">API connection unavailable</h3><p className="mx-auto mt-2 max-w-lg text-sm leading-6 text-[var(--muted)]">{message ?? "Start the FastAPI adapter, then retry. No infrastructure action has been performed."}</p>{retry && <Button variant="secondary" className="mt-5" onClick={retry}><RefreshCw className="h-4 w-4" />Retry connection</Button>}</Card>; }
export function EmptyState({ title, description }: { title: string; description: string }) { return <Card className="p-8 text-center"><Box className="mx-auto h-9 w-9 text-[var(--muted)]" /><h3 className="mt-4 font-semibold">{title}</h3><p className="mt-2 text-sm text-[var(--muted)]">{description}</p></Card>; }
export function WarningCallout({ children }: { children: React.ReactNode }) { return <div className="flex gap-3 rounded-xl border border-[rgba(242,184,75,.25)] bg-[rgba(242,184,75,.08)] p-4 text-sm text-[#f7d88e]"><AlertTriangle className="mt-0.5 h-4 w-4 shrink-0" />{children}</div>; }
