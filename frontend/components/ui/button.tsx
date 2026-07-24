import { cn } from "@/lib/cn";

const variants = {
  primary: "bg-[var(--brand)] text-white hover:bg-[#5aa9ef] shadow-[0_10px_30px_rgba(47,127,211,.22)]",
  secondary: "border border-[var(--border-strong)] bg-white/[.035] text-[var(--text)] hover:bg-white/[.07]",
  ghost: "text-[var(--muted)] hover:bg-white/[.05] hover:text-white",
  danger: "border border-[rgba(240,107,120,.35)] bg-[rgba(240,107,120,.1)] text-[#ff9aa5] hover:bg-[rgba(240,107,120,.16)]",
  success: "border border-[rgba(53,212,154,.35)] bg-[rgba(53,212,154,.1)] text-[#7be6bd] hover:bg-[rgba(53,212,154,.16)]",
};

export function Button({ className, variant = "primary", children, ...props }: React.ButtonHTMLAttributes<HTMLButtonElement> & { variant?: keyof typeof variants }) {
  return <button className={cn("inline-flex min-h-10 items-center justify-center gap-2 rounded-xl px-4 py-2 text-sm font-semibold transition disabled:cursor-not-allowed disabled:opacity-45", variants[variant], className)} {...props}>{children}</button>;
}
