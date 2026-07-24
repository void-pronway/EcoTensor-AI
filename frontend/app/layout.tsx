import type { Metadata, Viewport } from "next";
import "./globals.css";
import { Providers } from "@/components/providers";

export const metadata: Metadata = {
  title: { default: "EcoTensor AI", template: "%s | EcoTensor AI" },
  description: "Transparent GPU decision intelligence for safer thermals, lower cost, and deadline-safe AI infrastructure.",
  icons: { icon: "/ecotensor-logo-v2.png" },
};

export const viewport: Viewport = { themeColor: "#050c16", colorScheme: "dark" };

export default function RootLayout({ children }: Readonly<{ children: React.ReactNode }>) {
  return (
    <html lang="en">
      <body>
        <Providers>{children}</Providers>
      </body>
    </html>
  );
}
