import type { Metadata } from "next";

// Use the canonical public origin, never a request host or a preview deployment URL.
export const siteUrl = new URL(process.env.SITE_URL || "https://billraklo.vercel.app").origin;
export const siteTitle = "Billraklo | WhatsApp Invoice Collection for Accountants";
export const siteDescription =
  "Collect client invoices on WhatsApp, extract invoice details, and review bills by client. Billraklo keeps paperwork digital for chartered accountants.";

export const socialImage = {
  url: `${siteUrl}/og/landing.png`,
  width: 1912,
  height: 867,
  type: "image/png",
  alt: "Billraklo landing page: Take client invoices from WhatsApp to your books.",
};

export function publicPageMetadata(
  title: string,
  description: string,
  pathname: string,
): Metadata {
  return {
    title,
    description,
    alternates: { canonical: new URL(pathname, siteUrl).href },
    openGraph: {
      type: "website",
      locale: "en_IN",
      siteName: "Billraklo",
      title,
      description,
      url: new URL(pathname, siteUrl).href,
      images: [socialImage],
    },
    twitter: {
      card: "summary_large_image",
      title,
      description,
      images: [{ url: socialImage.url, alt: socialImage.alt }],
    },
  };
}
