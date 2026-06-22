// Shared helper utilities that eliminate repetitive patterns across the
// VuePress configuration files.

import type { HeadConfig } from "vuepress";
import type { SidebarObjectOptions } from "vuepress-theme-hope";

// ---------------------------------------------------------------------------
// Meta / head tag helpers
// ---------------------------------------------------------------------------

/** Shorthand for `<meta name="..." content="...">` */
export function metaName(name: string, content: string): HeadConfig {
  return ["meta", { name, content }];
}

/** Shorthand for `<meta property="..." content="...">` */
export function metaProperty(property: string, content: string): HeadConfig {
  return ["meta", { property, content }];
}

/** Generate the standard Open Graph image tags (name, property, secure_url). */
export function ogImageTags(imageUrl: string): HeadConfig[] {
  return [
    metaName("og:image", imageUrl),
    metaProperty("og:image", imageUrl),
    metaName("og:image:secure_url", imageUrl),
  ];
}

// ---------------------------------------------------------------------------
// Sidebar helpers
// ---------------------------------------------------------------------------

interface SidebarSection {
  path: string;   // e.g. "golang"
  text: string;   // display label
  icon?: string;  // FontAwesome icon name, defaults to "laptop-code"
}

/**
 * Build a `SidebarObjectOptions` map from an array of section descriptors.
 *
 * Each section follows the identical pattern currently copy-pasted five times
 * in sidebar.ts — a single-element array with `children: "structure"`.
 */
export function buildSidebar(sections: SidebarSection[]): SidebarObjectOptions {
  const result: SidebarObjectOptions = {};
  for (const { path, text, icon = "laptop-code" } of sections) {
    result[`/${path}/`] = [
      {
        text,
        icon,
        link: `${path}/`,
        children: "structure",
      },
    ];
  }
  return result;
}

// ---------------------------------------------------------------------------
// PWA icon helpers
// ---------------------------------------------------------------------------

interface PwaIcon {
  src: string;
  sizes: string;
  type?: string;
  purpose?: "maskable" | "any";
}

/** Build a PWA manifest icon entry with sensible defaults. */
export function pwaIcon(
  src: string,
  sizes: string,
  purpose?: "maskable" | "any",
): PwaIcon {
  const entry: PwaIcon = { src, sizes, type: "image/png" };
  if (purpose) entry.purpose = purpose;
  return entry;
}
