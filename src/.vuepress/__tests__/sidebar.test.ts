import { describe, it, expect, vi } from "vitest";

vi.mock("vuepress-theme-hope", () => ({
  sidebar: (config: unknown) => config,
}));

import sidebar from "../sidebar.js";

describe("sidebar configuration", () => {
  it("exports a valid sidebar object", () => {
    expect(sidebar).toBeDefined();
    expect(typeof sidebar).toBe("object");
  });

  it("defines all expected top-level routes", () => {
    const keys = Object.keys(sidebar);
    expect(keys).toContain("/golang/");
    expect(keys).toContain("/计算机基础/");
    expect(keys).toContain("/架构/");
    expect(keys).toContain("/训练营/");
    expect(keys).toContain("/中间件/");
  });

  it("each route has at least one sidebar group", () => {
    for (const [route, groups] of Object.entries(sidebar)) {
      expect(Array.isArray(groups)).toBe(true);
      expect((groups as unknown[]).length).toBeGreaterThan(0);
    }
  });

  it("golang sidebar has correct structure", () => {
    const golangItems = sidebar["/golang/"] as Array<Record<string, unknown>>;
    expect(golangItems).toHaveLength(1);
    const group = golangItems[0];
    expect(group.text).toBe("golang知识体系");
    expect(group.icon).toBe("laptop-code");
    expect(group.link).toBe("golang/");
    expect(group.children).toBe("structure");
  });

  it("all sidebar groups have required fields", () => {
    for (const [, groups] of Object.entries(sidebar)) {
      for (const group of groups as Array<Record<string, unknown>>) {
        expect(group).toHaveProperty("text");
        expect(group).toHaveProperty("icon");
        expect(group).toHaveProperty("children");
      }
    }
  });
});
