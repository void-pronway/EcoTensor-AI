"use client";

import { useState } from "react";
import { Sidebar } from "@/components/layout/sidebar";
import { Topbar } from "@/components/layout/topbar";

export function ConsoleShell({ children }: { children: React.ReactNode }) {
  const [open, setOpen] = useState(false);
  return <div className="min-h-screen"><Sidebar open={open} onClose={() => setOpen(false)} />{open && <button className="fixed inset-0 z-40 bg-black/60 lg:hidden" onClick={() => setOpen(false)} aria-label="Close navigation overlay" />}<div className="lg:pl-72"><Topbar onOpenNavigation={() => setOpen(true)} /><main className="px-4 py-6 md:px-6 md:py-8 xl:px-8"><div className="mx-auto max-w-[1600px]">{children}</div></main></div></div>;
}
