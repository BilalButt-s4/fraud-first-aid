import type { Metadata } from "next";
import type { ReactNode } from "react";
import "./globals.css";

export const metadata: Metadata = {
  title: "Fraud First Aid",
  description: "What to do when money is stolen from your bank account in Pakistan",
};

export default function RootLayout({ children }: { children: ReactNode }) {
  return (
    <html lang="en">
      <body>
        <main>{children}</main>
        <footer>
          This is general information, not legal advice. Never share your PIN,
          OTP, password or CVV with anyone.
        </footer>
      </body>
    </html>
  );
}
