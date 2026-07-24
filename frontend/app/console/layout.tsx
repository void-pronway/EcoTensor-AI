import type { Metadata } from "next";
import { ConsoleShell } from "@/components/layout/console-shell";

export const metadata: Metadata = { title: "Operator Console" };

export default function ConsoleLayout({ children }: { children: React.ReactNode }) {
  return <ConsoleShell>{children}</ConsoleShell>;
}
