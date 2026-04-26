import "./globals.css";
import type { Metadata } from "next";

export const metadata: Metadata = {
  title: "Automation Exposure — Frey-Osborne + LLM-era",
  description: "Composite occupation-level automation exposure with transition pathways.",
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}
