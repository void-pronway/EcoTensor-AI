"use client";

import { X } from "lucide-react";
import { Button } from "@/components/ui/button";

export function Modal({ open, onClose, title, description, children, footer }: { open: boolean; onClose: () => void; title: string; description?: string; children?: React.ReactNode; footer?: React.ReactNode }) {
  if (!open) return null;
  return <div className="fixed inset-0 z-[100] grid place-items-center bg-black/70 p-4 backdrop-blur-sm" role="dialog" aria-modal="true"><div className="glass w-full max-w-lg rounded-2xl p-6 shadow-2xl"><div className="flex items-start justify-between gap-4"><div><h2 className="text-xl font-semibold">{title}</h2>{description && <p className="mt-2 text-sm leading-6 text-[var(--muted)]">{description}</p>}</div><button onClick={onClose} className="rounded-lg p-2 text-[var(--muted)] hover:bg-white/5 hover:text-white" aria-label="Close"><X className="h-5 w-5" /></button></div>{children && <div className="mt-5">{children}</div>}{footer && <div className="mt-6 flex justify-end gap-2">{footer}</div>}</div></div>;
}
