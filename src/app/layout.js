import "./globals.css";

export const metadata = {
  title: "RevenueOS | Hong Kong Growth Intelligence",
  description: "Independent GTM engineering proof of concept for Aspire"
};

export default function RootLayout({ children }) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}
